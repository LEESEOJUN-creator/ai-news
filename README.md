# 매일 읽는 AI 뉴스 · 백엔드 & AX

[자동 발행 기록](https://github.com/LEESEOJUN-creator/ai-news/actions/workflows/daily-news.yml) · [최신 보고서](2026/12/2026-12-30.md)

## 2026-12-30 · 백엔드와 AI 업무 자동화

한국시간 14:26 기준 · 최근 48시간 · 6건 선정 · 출처 17/17곳 확인

## 오늘의 AI 뉴스

### 1. [AWS, 무인 코딩 에이전트에 개별 인증을 적용하는 방법 공개](<https://aws.amazon.com/blogs/machine-learning/no-human-no-browser-no-problem-governed-model-access-with-amazon-bedrock-agentcore/>)

**AWS ML** · 12월 30일

AWS는 에이전트마다 OAuth 2.0 클라이언트 자격 증명을 부여하고, 짧은 시간만 유효한 토큰으로 모델에 접근하는 구조를 소개했다. 특정 에이전트의 신규 토큰 발급을 막아도 이미 발급된 토큰은 만료 전까지 유효할 수 있다.

**실무 적용 아이디어**  테스트 환경에서 토큰 발급을 중단한 후 신규 발급과 기존 토큰 사용이 각각 언제 차단되는지 기록한다.

### 2. [아스테로모프, 연구 맥락에 따라 논문 순위를 바꾸는 아스테로랭크 개발](<https://www.aitimes.com/news/articleView.html?idxno=218977>)

**AI타임스** · 12월 29일

아스테로랭크는 검색어에 연구 목적과 실험 조건을 더해 후보 논문의 순서를 다시 매긴다. 같은 검색어라도 조사 의도에 따라 다른 문헌을 먼저 보여주는 방식이다.

**실무 적용 아이디어**  같은 질문 10개에 연구 목적을 넣은 경우와 뺀 경우를 비교한다. 상위 3개 결과에 정답 문서가 포함된 횟수를 기록한다.

### 3. [GitHub 인터뷰 · AI 에이전트를 설계할 때 무엇이 잘못될 수 있을까?](<https://blog.github.com/security/niels-provos-on-bcrypt-honeypots-ai-agents-and-imagining-how-things-go-wrong/>)

**GitHub Blog** · 12월 30일

bcrypt 공동 개발자 닐스 프로보스가 AI 에이전트의 안전과 시스템이 예상과 다르게 작동할 가능성을 미리 생각하는 습관에 관해 이야기했다.

**실무 적용 아이디어**  문서 요약 에이전트의 도구 목록에서 읽기와 쓰기 권한을 구분한다. 읽기 전용 계정으로 실행해도 완료되는 작업의 비율을 확인한다.

### 4. [구글이 돌아본 2026년 주요 발표 60건](<https://blog.google/innovation-and-ai/technology/ai/google-announcements-recap-2026/>)

**Google AI** · 12월 30일

구글이 Gemma 4 공개 모델과 기업용 에이전트 개발 도구 등 올해 발표한 제품과 기술을 월별로 정리했다. AI 인프라 분야에서는 학습용 TPU 8t와 추론용 TPU 8i를 구분해 소개했다.

**실무 적용 아이디어**  모델을 직접 운영하는 방식과 외부 API를 사용하는 방식으로 같은 요약 과제를 설계한다. 월간 요청량에 따른 예상 비용과 원문이 전송되는 위치를 비교한다.

### 5. [GitHub가 내부 DNS 장애의 원인을 찾기 쉽게 만든 방법](<https://blog.github.com/engineering/architecture-optimization/re-architecting-githubs-dns-building-a-simpler-more-resilient-stack/>)

**GitHub Blog** · 12월 29일

GitHub는 도메인을 IP 주소로 바꾸는 DNS 조회가 실패할 때 여러 구성 요소에서 비슷한 증상이 나타나 원인 파악이 어려웠다고 설명했다. 이를 개선하기 위해 DNS 처리 구조를 단순화했다.

**실무 적용 아이디어**  로컬 테스트에서 이름 조회 실패와 모델 API 응답 지연을 각각 재현한다. 요청 기록만으로 두 원인을 구분할 수 있는지 확인한다.

### 6. [1,200개 넘는 에이전트 중 하나를 고르는 3단계 라우팅](<https://arxiv.org/abs/2612.45484>)

**arXiv · 공개 논문** · 12월 30일

연구진은 AWS 지원 업무 데이터에서 의미 검색으로 후보를 추리고, 관련성 순으로 다시 정렬한 뒤 LLM이 최종 선택하도록 했다. 이 실험에서 Haiku 4.5의 선택 성능은 Opus 4.8과 비슷했고 모델 비용은 약 10%였다고 보고했다.

**실무 적용 아이디어**  가상 도구 20개와 질문 30개로 시작한다. 모든 도구를 모델에 전달할 때와 후보 3개만 전달할 때의 선택 정확도, 입력 토큰 수, 응답 시간을 비교한다.

## 오늘의 실무 스킬 · 자동화 작업의 중복 실행 막기

무인 에이전트가 같은 요청을 재시도하는 상황을 가정한 실습 · [참고 프로젝트](https://github.com/testcontainers/testcontainers-java)

1. **실습**  가상 신청서에 요청 ID를 붙이고 같은 ID로 등록 API를 두 번 동시에 호출한다. DB에 고유 제약을 걸기 전후를 비교한다.
2. **포트폴리오에 남길 것**  요청 수와 실제 저장 건수, 중복 요청의 응답 코드를 표로 남긴다.

**면접 질문**  DB에는 한 번만 저장됐는데 외부 알림이 두 번 나갔다면 어떻게 고칠까요?

<details>
<summary>답변 방향 보기</summary>

DB 트랜잭션의 범위와 외부 호출의 경계를 나눠 설명하고, 발송 기록과 수신 측 중복 제거를 함께 검토한다.

</details>

## 오늘 써볼 도구와 기술

공식 GitHub 릴리스 20/20곳 확인 · 최근 7일 이내 업데이트와 활용 팁을 구분했습니다.

### 개발 도구 · [n8n](<https://github.com/n8n-io/n8n>)

여러 서비스의 작업을 순서대로 연결해 반복 업무를 자동화한다.

**활용 예시**  새 RSS 글이 올라오면 주소로 중복을 걸러 제목과 링크만 시트에 쌓아 보세요.

**최근 릴리스**  [n8n 1.123.113](<https://github.com/n8n-io/n8n/releases/tag/n8n%401.123.113>) · 12월 29일

n8n 1.x에서 axios, undici, vue-i18n 등 의존 라이브러리를 업데이트했다.

### 플러그인·MCP · [GitHub MCP Server](<https://github.com/github/github-mcp-server>) · 활용 팁

AI 도구가 GitHub의 이슈와 코드 변경 내용을 읽을 수 있도록 연결한다.

**활용 예시**  공개 예제 저장소에서 읽기 권한만 주고 PR 변경 사항과 테스트가 빠진 부분을 표로 정리해 보세요.

### 구현 기술 · [llama.cpp](<https://github.com/ggml-org/llama.cpp>)

GGUF 형식의 모델을 CPU나 GPU에서 실행하는 추론 엔진이다.

**활용 예시**  같은 모델의 4비트와 8비트 버전으로 메모리 사용량과 초당 생성 토큰 수를 비교해 보세요.

**최근 릴리스**  [b13810](<https://github.com/ggml-org/llama.cpp/releases/tag/b13810>) · 12월 30일

MobileNetV5에서 채널별 합성곱(depthwise convolution)을 직접 계산하도록 구현을 변경했다.

> Qwen3.5 9B의 초안을 원문과 대조해 보완했습니다. 적용 아이디어와 실습은 제안이며, 실제 결과는 직접 측정해 기록하세요.

## 최근 발행일

- [2026-12-30](2026/12/2026-12-30.md)

## 수집과 발행

- 매일 한국시간 오전 8시에 GitHub Actions가 실행됩니다. 보고서가 없으면 8시 37분에 한 번 더 시도합니다.
- 최근 48시간의 소식 중 지난 14회에 소개한 주소와 당일 중복 제목을 제외하고 최대 6건을 고릅니다.
- 모델 서빙, API, 검색, 에이전트와 업무 자동화 구현 사례를 우선합니다. 새 논문이 있으면 한 자리를 배정합니다.
- 매일 뉴스와 관련된 [실무 스킬](practice.py)을 하나 골라 실습, 측정할 항목, 면접 질문과 답변 방향을 제시합니다.
- 별도로 [20개 프로젝트](toolbox.py)의 공식 GitHub 릴리스를 읽고 개발 도구, 플러그인·MCP, 구현 기술을 하나씩 소개합니다. MCP는 AI가 브라우저 같은 외부 도구를 사용할 수 있도록 연결하는 규격입니다.
- 최근 3회에 소개하지 않은 프로젝트와 최근 7일간의 새 릴리스를 우선합니다. 새 소식이 없으면 미리 작성한 활용 팁을 순환합니다.
- GitHub 실행 환경에서 [llama.cpp](https://github.com/ggml-org/llama.cpp)와 [Qwen3.5 9B Q4_K_M](https://huggingface.co/unsloth/Qwen3.5-9B-GGUF)으로 요약합니다. 별도 유료 API 키는 사용하지 않습니다.
- 설명이 없으면 본문 요약을 생략합니다. 모델 기동 실패, 뉴스 출처 3곳 미만 또는 뉴스 절반 이상이 생성에 실패하면 발행을 보류합니다.
- 수동 실행은 **Actions → Daily AI news → Run workflow**에서 가능합니다. 오늘 보고서를 다시 작성하려면 실행 시 해당 옵션을 선택합니다.

### 출처

[AWS ML](https://aws.amazon.com/blogs/machine-learning/feed/) · [Spring](https://spring.io/blog.atom) · [GitHub Engineering](https://github.blog/engineering/feed/) · [Spring AI](https://github.com/spring-projects/spring-ai/releases.atom) · [MCP Java SDK](https://github.com/modelcontextprotocol/java-sdk/releases.atom) · [OpenAI](https://openai.com/news/rss.xml) · [Anthropic](https://www.anthropic.com/news) · [Google DeepMind](https://deepmind.google/blog/rss.xml) · [Google AI](https://blog.google/technology/ai/rss/) · [NVIDIA](https://blogs.nvidia.com/feed/) · [NVIDIA Developer](https://developer.nvidia.com/blog/feed/) · [Hugging Face](https://huggingface.co/blog/feed.xml) · [GitHub AI](https://github.blog/ai-and-ml/feed/) · [vLLM](https://github.com/vllm-project/vllm/releases.atom) · [Transformers](https://github.com/huggingface/transformers/releases.atom) · [AI타임스](https://www.aitimes.com/rss/allArticle.xml) · [arXiv](https://rss.arxiv.org/rss/cs.AI)
