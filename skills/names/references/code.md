# 코드 — 서버 · DB · 화면 코드 · AI 검색

「빠르게 해 줘」「안 죽게 해 줘」를 정확한 이름으로 바꾼다. **재고 나서 고른다**: 어디가 막히는지 먼저 측정하고, 증상에 맞는 것 하나만 넣는다. 작은 서비스에 미리 넣지 않는다. 최소 품질 항목(구조·오류·로그·백업)은 `dev:design`의 `engineering-baseline.md`가 맡는다.

## 느리거나 사람이 몰릴 때

| 증상 | 이름 | 주의 |
|---|---|---|
| 같은 것을 자꾸 읽는다 | 캐시 cache (아래 표) | 색인·N+1부터 고친다. 캐시는 낡은 값을 감수하는 선택이다 |
| 서버 한 대가 꽉 찼다 | 로드밸런서 load balancer + 서버 여러 대 | 로그인·업로드 상태를 서버 메모리에 두면 안 된다 |
| DB 읽기가 바쁘다 | 읽기 복제본 read replica | 방금 쓴 값이 바로 안 보일 수 있다. 쓴 직후 읽기는 원본에서 |
| 메일 발송처럼 나중에 해도 된다 | 작업 큐 queue | 두 번 실행돼도 같은 결과가 되게(멱등 idempotent) |
| 사진·파일이 무겁다 | CDN | 바꾼 파일은 이름도 바꾼다 |

## 캐시

| 이름 | 뜻 | 고를 때 |
|---|---|---|
| cache-aside | 앱이 캐시를 먼저 보고, 없으면 DB에서 채운다 | 기본값 |
| read-through | 캐시가 대신 DB를 읽어 온다 | 라이브러리가 해 줄 때 |
| write-through | 캐시와 DB에 함께 쓴다 | 읽기와 쓰기 값이 늘 같아야 할 때. 쓰기가 느리다 |
| write-back | 캐시에만 쓰고 나중에 몰아 쓴다 | 잃어도 되는 값(조회수). **돈·주문에는 쓰지 않는다** |
| TTL | 정한 시간이 지나면 버린다 | 거의 항상 함께 |

캐시가 한꺼번에 비면 요청이 모두 DB로 몰린다(cache stampede). 원인마다 막는 법이 다르다.

| 원인 | 이름 | 대가 |
|---|---|---|
| 여러 개가 같은 때 만료 | 만료 엇갈리기 TTL jitter | 인기 자료 하나가 비는 것은 못 막는다 |
| 인기 자료 하나가 만료 | 한 명만 다녀오기 lock · single flight | 나머지는 기다린다 |
| DB가 느리다 | 옛 값 먼저 주기 stale-while-revalidate | 재고·잔액에는 쓰지 않는다 |
| 캐시 서버가 죽었다 | 서버 안 작은 캐시 two-level cache | 서버마다 값이 다를 수 있다 |

## 남의 서비스를 부르거나 여러 서비스가 함께 저장할 때

| 이름 | 뜻 | 주의 |
|---|---|---|
| timeout | 정한 시간 뒤 포기 | 아래 것들보다 먼저 |
| retry + exponential backoff + jitter | 간격을 늘리고 흩어서 다시 보낸다 | 바로 다시 보내면 장애가 커진다. 결제 같은 쓰기는 멱등 키가 있을 때만 |
| circuit breaker | 실패가 쌓이면 잠시 끊고, 하나만 보내 본 뒤 되돌린다 | 끊긴 동안 보일 화면을 정한다 |
| rate limiter (token bucket) | 정한 속도만큼 받고 넘치면 429 | |
| transactional outbox | 저장과 「알릴 일」을 한 트랜잭션에 쓰고 따로 보낸다 | 받는 쪽은 두 번 와도 괜찮아야 한다 |
| saga | 여러 서비스의 일을 차례로 하고, 실패하면 되돌리는 일을 한다 | DB가 하나면 쓰지 않는다. 트랜잭션이면 된다 |

## 동시에 고칠 때 — 값이 사라지거나 규칙이 깨짐

| 이름 | 보이는 것 | 막는 법 |
|---|---|---|
| lost update | 둘이 팔았는데 재고가 하나만 줄었다 | `SET stock = stock - 1 WHERE stock > 0` 한 문장. 또는 버전 칸 |
| write skew | 각자 확인하고 고쳤더니 「최소 1명」 규칙이 깨졌다 | Serializable + 실패하면 다시 하기, 또는 확인한 행을 `FOR UPDATE`로 잠근다 |
| phantom read | 다시 세니 없던 행이 있다 | 격리 수준을 올리거나 유일 제약 |
| non-repeatable read | 같은 것을 두 번 읽었는데 값이 다르다 | Repeatable Read |
| dirty read | 취소된 값을 읽었다 | Read Committed 이상 |
| deadlock | 서로 기다리다 멈춘다 | 늘 같은 순서로 잠근다. 실패한 쪽은 다시 한다 |

기본 격리 수준은 PostgreSQL이 Read Committed, MySQL InnoDB가 Repeatable Read다. 기본값만으로 lost update가 막힌다고 믿지 않는다.

## 요청이 지나는 문 — 빠진 문 찾기

| 문 | 막는 사고 | 거절 |
|---|---|---|
| 암호화 TLS | 엿듣기 | |
| 요청 제한 rate limiting | 비밀번호 무한 대입 | 429 |
| 인증 authentication — 누구인가 | 로그인 없이 접근 | 401 |
| **인가 authorization — 이 사람 것인가** | **주소의 번호만 바꿔 남의 자료 열기(IDOR)** | 403 또는 404 |
| 입력 검사 + 값 따로 보내는 쿼리 | SQL 주입 | 400 |
| 비밀 관리 | 코드에 적은 키 유출 | |
| 감사 로그 audit log | 못 막아도 흔적은 남는다 | |

가장 자주 빠지는 문은 인가다. 확인: 계정 둘을 만들어 한쪽 자료 번호를 다른 쪽으로 연다.

로그인 유지: 세션 session은 서버가 명단을 들어 바로 끊을 수 있다. JWT는 서버가 서명만 보므로 만료 전에 거두기 어렵다. 강제 로그아웃이 필요하면 세션부터 고른다. JWT를 쓰면 짧은 access token에 따로 보관한 refresh token을 붙인다.

## 코드 구조 이름

| 증상 | 이름 |
|---|---|
| 방식마다 `if`가 는다 | 전략 strategy |
| 종류마다 만드는 코드가 흩어졌다 | 팩토리 factory |
| 바깥 응답 모양이 우리와 다르다 | 어댑터 adapter |
| 로그·권한을 여러 함수에 덧댄다 | 데코레이터 decorator |
| 검사를 차례로 하다 걸리면 멈춘다 | 책임 연쇄 chain of responsibility(미들웨어) |
| 로딩·오류 깃발이 서로 어긋난다 | 상태 머신 state machine — 찾기는 `dev:audit` |
| 부품에 옵션이 계속 는다 | 컴파운드 컴포넌트 compound component |
| 화면마다 같은 로직을 베낀다 | 커스텀 훅 custom hook |

싱글턴 singleton은 시험이 어려워져 피한다. 한 곳에서 만들어 넘긴다. `if` 두세 개면 패턴 없이 둔다.

## 화면이 버벅일 때

| 증상 | 이름 |
|---|---|
| 글자를 칠 때마다 요청이 간다 | 디바운스 debounce(멈춘 뒤 한 번) + 앞 요청 취소 `AbortController` |
| 스크롤 처리가 너무 자주 돈다 | 스로틀 throttle(정한 간격에 한 번) |
| 긴 목록이 느리다 | 가상 스크롤 virtual list |
| 처음 여는 것이 느리다 | 지연 로딩 lazy loading · 코드 나누기 code splitting · 화면 크기에 맞는 사진 `srcset` |
| 한 곳을 고치면 전부 다시 그린다(React) | ① 상태 내리기 state colocation ② `children`으로 넘기기 ③ Context 쪼개기 ④ 그래도 느리면 `memo` · `useMemo` · `useCallback` |

어디서 그리나: CSR(브라우저, 로그인 뒤 화면) · SSR(요청마다 서버, 검색에 걸려야 하고 자주 바뀜) · SSG(빌드할 때 한 번, 안내문·글) · ISR(만들어 둔 것을 주기로 새로).

## 문서를 찾아 답하는 AI (RAG)

| 때 | 이름 |
|---|---|
| 문서가 한 번에 다 들어간다 | 검색 없이 통째로 넣고 프롬프트 캐시. **여기부터 본다** |
| 품번·고유명사를 찾는다 | BM25(낱말) |
| 말은 다른데 뜻이 같다 | 임베딩 dense |
| 둘 다 | 하이브리드 hybrid(RRF로 순위 합치기) |
| 후보는 맞는데 순서가 나쁘다 | 리랭커 reranker |
| 질문이 짧고 애매하다 | 질문 고쳐 쓰기 query rewriting · HyDE |
| 「전체적으로 무슨 내용?」 | GraphRAG |
| 한 번 찾아서는 모자란다 | 에이전틱 agentic RAG |

바꾸기 전에 질문과 정답 묶음을 만들어 찾은 비율을 잰다.

## 시키는 문장

「재고 줄이기를 한 문장 UPDATE로 바꿔 줘(lost update 막기). 둘이 동시에 마지막 하나를 사는 시험도 넣고.」 이름과 함께 **확인할 시험**을 같이 시킨다.

## 출처

- 이름 묶음: 인스타 techgraphics.kr(2026-12-20~28) `DhfZiDaTzFr` 규모 · `DhUPRLcss8S` `Dhf1aDfPs2S` 캐시 · `DhPg_pMTIrR` 분산 · `DhSFqwDuT_V` `DhRqP5sp79p` 동시성 · `DhPNnn5zn6u` 보안 · `Dhge4JCNlff` 로그인 · `DhSpNCqsK9n` `DhTtKozPrM8` 패턴 · `DhaQB5nujHw` `DheilDzOdgC` 화면 성능 · `DhRIHjLzVaP` 그리는 곳 · `DhNXuj-OnIa` `DhWK9qvvHTs` RAG — 올린 사람 말.
- 확인(2026-12-30): PostgreSQL 기본 격리 수준과 「Serializable은 다시 하기가 필요하다」는 postgresql.org 문서, InnoDB 기본값은 dev.mysql.com 문서.
- 증상 칸, 「고를 때」, 주의의 대부분과 timeout·멱등·N+1은 이 스킬의 판단이다.
