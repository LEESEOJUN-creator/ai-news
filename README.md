# 매일 읽는 AI 뉴스 · 백엔드 & AX

[자동 발행 기록](https://github.com/LEESEOJUN-creator/ai-news/actions/workflows/daily-news.yml) · [최신 보고서](2027/01/2027-01-01.md)

## 2027-01-01 · 백엔드와 AI 업무 자동화

한국시간 12:38 기준 · 최근 48시간 · 5건 선정 · 출처 16/17곳 확인

## 오늘의 AI 뉴스

### 1. [행안부, 종이 민원서류 AI 판독 및 생성 AI 검색 기능 도입](<https://www.aitimes.com/news/articleView.html?idxno=219041>)

**AI타임스** · 01월 01일

행정안전부는 지방정부의 노후 시스템을 개선하기 위해 1527억원을 투입해 AI 기반 민원서류 판독과 생성 AI 검색 기능을 갖춘 차세대 지방행정공통시스템을 구축한다. 검색증강생성 (RAG) 기술을 활용해 응답 정확도를 90% 이상으로 높이고 AI 환각 발생률을 5% 이하로 낮추는 것을 목표로 한다.

**실무 적용 아이디어**  민원 신청 폼 데이터를 입력받아 AI가 누락된 항목을 찾아내는 간단한 백엔드 스크립트를 작성해 테스트한다. 입력으로는 실제 민원 데이터 샘플을, 확인 지표로는 AI가 찾은 누락 항목 수와 실제 누락 항목 수의 일치율을 기록한다.

### 2. [국내 연구진이 기억과 추론을 통합한 로봇 AI 'WoRV-0' 공개](<https://www.aitimes.com/news/articleView.html?idxno=219085>)

**AI타임스** · 01월 01일

마음AI와 서울대, KAIST, 스위스 취리히연방공대 공동 연구진은 90억 매개변수를 가진 시각언어모델인 WoRV-0을 공개하며, 기존 로봇 전문 AI 대비 로봇 제어 학습에 필요한 GPU 사용 시간을 82분의 1 수준으로 줄였다고 밝혔다.

**실무 적용 아이디어**  입력: 학습 데이터셋과 GPU 자원 제한 조건, 확인 지표: 학습 소요 시간과 모델 성능 비교

### 3. [드롭박스가 AWS Quick으로 제품 출시 준비 프로세스 자동화](<https://aws.amazon.com/blogs/machine-learning/dropbox-transforms-product-launch-process-with-aws-quick/>)

**AWS ML** · 12월 31일

드롭박스는 20개 이상의 시스템에서 릴리스 노트와 지원 가이드를 수동으로 정리하는 40 시간의 작업을, 비기술 팀이 소유할 수 있는 AWS Quick Flows와 Knowledge Bases 기반 AI 파이프라인으로 대체했습니다.

**실무 적용 아이디어**  백엔드 팀이 여러 데이터 소스에서 수집한 로그를 자동으로 분석하고 요약하는 실험을 위해, 입력으로 원본 로그 파일과 출력으로 생성된 요약 리포트를 설정하고, AWS Quick Flows의 기본 템플릿을 활용해 데이터 흐름을 구축한 뒤 처리 시간을 측정한다.

### 4. [인디언 개발자들이 오후 한 번에 작동하는 앱을 만들다](<https://aws.amazon.com/blogs/machine-learning/from-first-sign-in-to-working-app-aws-quick-user-group-bengaluru/>)

**AWS ML** · 12월 31일

99명의 참석자가 에이전틱 AI를 처음 접한 채로 오후 한 시간 동안 AWS Quick를 활용해 작동하는 앱을 완성했다.

**실무 적용 아이디어**  무료 웹 버전과 자기 주도 워크숍을 활용해 간단한 데이터 처리 앱을 1 시간 안에 구축해 결과를 확인하는 실험을 진행한다.

### 5. [Machine Studying, AI 에이전트가 원본 코퍼스만으로 새로운 도메인 전문성을 키우는 문제 정의](<https://arxiv.org/abs/2612.47254>)

**arXiv · 공개 논문** · 12월 31일

AI 에이전트가 인간 전문가가 없는 새로운 도메인에서 원본 코퍼스만 활용해 어떻게 전문성을 키울 수 있는지 연구하기 위해, 정보 구조 및 컴퓨팅 파워의 비대칭성을 활용해 StudyBench 벤치마크를 구축하고 읽기 암기 연습 등 다양한 학습 방식을 비교해 실습이 가장 명확한 전문성 향상을 보였음을 확인했다.

**실무 적용 아이디어**  Python 코드가 포함된 작은 코퍼스 하나를 입력받아 에이전트가 이를 학습한 후 새로운 함수 구현을 요청할 때, 에이전트가 생성한 코드를 StudyBench의 평가 기준과 유사하게 정확도 및 컴퓨팅 효율성을 기준으로 검증하는 실험을 설계한다.

## 오늘의 실무 스킬 · 모델 API의 동시 처리 한계 측정

뉴스 2번과 연결한 실습 · [참고 프로젝트](https://github.com/grafana/k6)

1. **실습**  로컬 API에 입력 길이와 출력 상한을 고정하고 예열한 뒤 동시 요청 1개와 4개로 각각 100건을 보낸다.
2. **포트폴리오에 남길 것**  초당 성공 건수, 오류율, p95(요청의 95%가 완료된 시간)를 한 표에 담는다.

**면접 질문**  처리량이 늘었는데 사용자가 더 느리다고 한다면 무엇을 확인할까요?

<details>
<summary>답변 방향 보기</summary>

대기 시간과 실제 생성 시간을 분리하고, 긴 요청이 짧은 요청을 지연시키는지 확인한다.

</details>

## 오늘 써볼 도구와 기술

공식 GitHub 릴리스 20/20곳 확인 · 최근 7일 이내 업데이트와 활용 팁을 구분했습니다.

### 개발 도구 · [n8n](<https://github.com/n8n-io/n8n>)

여러 서비스의 작업을 순서대로 연결해 반복 업무를 자동화한다.

**활용 예시**  새 RSS 글이 올라오면 주소로 중복을 걸러 제목과 링크만 시트에 쌓아 보세요.

**최근 릴리스**  [n8n 3.7.9](<https://github.com/n8n-io/n8n/releases/tag/n8n%403.7.9>) · 12월 31일

n8n 3.7.9 버전은 API와 코어에서 저장된 실행 데이터가 누락된 실행을 처리하는 문제를 수정했다.

### 플러그인·MCP · [Playwright MCP](<https://github.com/microsoft/playwright-mcp>) · 활용 팁

AI 에이전트가 브라우저의 버튼과 입력란을 찾아 조작하도록 연결한다.

**활용 예시**  테스트 페이지에서 필수 입력란을 비우고 제출했을 때 오류 안내가 표시되는지 확인해 보세요.

### 구현 기술 · [vLLM](<https://github.com/vllm-project/vllm>)

여러 사용자의 생성 요청을 묶어 GPU에서 처리하는 모델 서빙 엔진이다.

**활용 예시**  같은 길이의 요청을 1개와 4개씩 보내 첫 응답 시간과 전체 처리량을 비교해 보세요.

**최근 릴리스**  [v0.36.0](<https://github.com/vllm-project/vllm/releases/tag/v0.36.0>) · 12월 25일

vLLM 0.36.0 릴리스는 Qwen4 MoE, Amazon-FMR Ergo, Molmo3 등 다양한 새로운 모델과 멀티모달 기능을 추가했으며, Hopper 기반 GPU에서 FlashAttention 4를 활용한 네이티브 FP8-KV 주의 메커니즘과 NVFP4 KV 캐시를 도입하여 메모리 효율과 처리 속도를 높였습니다.

> 뉴스와 릴리스는 공개 피드에 기반한 AI 요약입니다. 적용 아이디어와 실습은 제안이며, 실제 결과는 직접 측정해 기록하세요.

## 최근 발행일

- [2027-01-01](2027/01/2027-01-01.md)
- [2026-12-31](2026/12/2026-12-31.md)
- [2026-12-30](2026/12/2026-12-30.md)

## 수집과 발행

- 한국시간 매일 오전 8시에 발행을 시작하도록 예약합니다. 오전 8시 37분, 오전 9시 23분, 낮 12시 23분에도 당일 보고서가 없을 때만 다시 시도합니다. GitHub의 예약 처리와 요약에 따라 게시 시각은 달라질 수 있습니다.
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
