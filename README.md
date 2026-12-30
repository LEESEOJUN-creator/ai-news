# 매일 읽는 AI 뉴스

[자동 발행 기록](https://github.com/LEESEOJUN-creator/ai-news/actions/workflows/daily-news.yml) · [최신 보고서](2026/12/2026-12-30.md)

## 2026-12-30 · AI 뉴스

한국시간 13:46 기준 · 최근 48시간 · 6건 선정 · 출처 12/12곳 확인

### 1. [래블업, 독자 개발한 디퓨전 언어 모델 '미르' 공개](<https://www.aitimes.com/news/articleView.html?idxno=218991>)

**AI타임스** · 12월 30일

래블업이 공개한 119억 매개변수 언어 모델은 여러 토큰을 동시에 생성한 뒤 반복해서 다듬는 방식으로 작동한다.

### 2. [닐스 프로보스가 말하는 AI 에이전트의 위험과 보안 설계](<https://blog.github.com/security/niels-provos-on-bcrypt-honeypots-ai-agents-and-imagining-how-things-go-wrong/>)

**GitHub AI** · 12월 30일

닐스 프로보스가 암호 해시 함수 bcrypt와 공격자를 유인하는 허니팟, AI 에이전트의 실패 가능성을 다룬다.

### 3. [아스테로모프, 맥락 기반 AI 문헌 검색 모델 '아스테로랭크' 개발](<https://www.aitimes.com/news/articleView.html?idxno=218977>)

**AI타임스** · 12월 29일

아스테로랭크는 검색어에 조사 목적과 실험 환경을 더해 연구 맥락에 맞는 문헌을 상단에 배치한다.

### 4. [구글, 2026년 주요 발표 60건을 월별로 정리](<https://blog.google/innovation-and-ai/technology/ai/google-announcements-recap-2026/>)

**Google AI** · 12월 30일

구글이 올해 공개한 AI 모델과 기기 등 주요 제품의 발표 일정을 한곳에 모았다.

### 5. [구글의 2026년 12월 AI 업데이트 모음](<https://blog.google/innovation-and-ai/technology/ai/google-ai-updates-december-2026/>)

**Google AI** · 12월 30일

### 6. [CPU에서 음성 인식과 언어 모델을 함께 실행하는 방법](<https://arxiv.org/abs/2612.41603>)

**arXiv · 공개 논문** · 12월 29일

연구진은 음성이 감지될 때만 인식 모델을 실행하고, 실제 기기의 처리 시간과 메모리 사용량을 기준으로 모델을 고르는 방법을 소개한다.

## 오늘 써볼 도구와 기술

공식 GitHub 릴리스 12/12곳 확인 · 최근 7일 이내 업데이트와 활용 팁을 구분했습니다.

### 개발 도구 · [n8n](<https://github.com/n8n-io/n8n>)

여러 서비스의 작업을 순서대로 연결해 반복 업무를 자동화한다.

**활용 예시**  새 RSS 글이 올라오면 주소로 중복을 걸러 제목과 링크만 시트에 쌓아 보세요.

**최근 릴리스**  [n8n 1.123.113](<https://github.com/n8n-io/n8n/releases/tag/n8n%401.123.113>) · 12월 29일

1.x 버전에서 네트워크 요청에 쓰이는 axios, undici 등 여러 라이브러리를 업데이트했다.

### 플러그인·MCP · [Playwright MCP](<https://github.com/microsoft/playwright-mcp>) · 활용 팁

AI 에이전트가 브라우저의 버튼과 입력란을 찾아 조작하도록 연결한다.

**활용 예시**  테스트 페이지에서 필수 입력란을 비우고 제출했을 때 오류 안내가 표시되는지 확인해 보세요.

### 구현 기술 · [llama.cpp](<https://github.com/ggml-org/llama.cpp>)

GGUF 형식의 모델을 CPU나 GPU에서 실행하는 추론 엔진이다.

**활용 예시**  같은 모델의 4비트와 8비트 버전으로 메모리 사용량과 초당 생성 토큰 수를 비교해 보세요.

**최근 릴리스**  [b13810](<https://github.com/ggml-org/llama.cpp/releases/tag/b13810>) · 12월 30일

MobileNetV5에서 이미지 특징을 채널별로 계산하는 합성곱 연산의 구현 방식을 변경했다.

> 뉴스는 공개 피드를 바탕으로 자동 요약했습니다. 오늘의 도구와 기술은 공식 프로젝트와 릴리스 기록을 확인해 정리했습니다.

## 최근 발행일

- [2026-12-30](2026/12/2026-12-30.md)

## 수집과 발행

- 매일 한국시간 오전 8시에 GitHub Actions가 실행됩니다. 보고서가 없으면 8시 37분에 한 번 더 시도합니다.
- 최근 48시간의 소식 중 지난 14회에 소개한 주소와 당일 중복 제목을 제외하고 최대 6건을 고릅니다.
- 최신 소식과 모델·추론·에이전트 등 개발 관련 주제를 우선합니다. 새 논문이 있으면 한 자리를 배정합니다.
- 별도로 [12개 프로젝트](toolbox.py)의 공식 GitHub 릴리스를 읽고 개발 도구, 플러그인·MCP, 구현 기술을 하나씩 소개합니다. MCP는 AI가 브라우저 같은 외부 도구를 사용할 수 있도록 연결하는 규격입니다.
- 최근 3회에 소개하지 않은 프로젝트와 최근 7일간의 새 릴리스를 우선합니다. 새 소식이 없으면 미리 작성한 활용 팁을 순환합니다.
- GitHub 실행 환경에서 [llama.cpp](https://github.com/ggml-org/llama.cpp)와 [Qwen3 4B Instruct](https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-GGUF)로 요약합니다. 별도 유료 API 키는 사용하지 않습니다.
- 설명이 부족하면 제목만 싣고, 요약에 실패하면 원제를 표시합니다. 확인한 출처가 3곳 미만이면 발행을 보류합니다.
- 수동 실행은 **Actions → Daily AI news → Run workflow**에서 가능합니다. 이미 발행한 날짜는 건너뜁니다.

### 출처

[OpenAI](https://openai.com/news/rss.xml) · [Anthropic](https://www.anthropic.com/news) · [Google DeepMind](https://deepmind.google/blog/rss.xml) · [Google AI](https://blog.google/technology/ai/rss/) · [NVIDIA](https://blogs.nvidia.com/feed/) · [NVIDIA Developer](https://developer.nvidia.com/blog/feed/) · [Hugging Face](https://huggingface.co/blog/feed.xml) · [GitHub AI](https://github.blog/ai-and-ml/feed/) · [vLLM](https://github.com/vllm-project/vllm/releases.atom) · [Transformers](https://github.com/huggingface/transformers/releases.atom) · [AI타임스](https://www.aitimes.com/rss/allArticle.xml) · [arXiv](https://rss.arxiv.org/rss/cs.AI)
