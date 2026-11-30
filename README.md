<!-- Banner is self-hosted in assets/ (no external render service). Colours match the portfolio. -->
<p align="center">
  <a href="https://tmkhang1999.github.io">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
      <img src="assets/banner-light.svg" alt="Khang Tran, Machine Learning Engineer, Paris" width="100%">
    </picture>
  </a>
</p>

<p align="center">
  <a href="https://tmkhang1999.github.io"><img src="https://img.shields.io/badge/Portfolio-0f172a?style=for-the-badge&logo=googlechrome&logoColor=38bdf8" alt="Portfolio"/></a>
  <a href="https://tmkhang1999.github.io/research.html"><img src="https://img.shields.io/badge/Research-0f172a?style=for-the-badge&logo=googlescholar&logoColor=38bdf8" alt="Research"/></a>
  <a href="https://www.linkedin.com/in/khangtm99/"><img src="https://img.shields.io/badge/LinkedIn-0f172a?style=for-the-badge&logoColor=38bdf8" alt="LinkedIn"/></a>
  <a href="mailto:khangtm99@gmail.com"><img src="https://img.shields.io/badge/Email-0f172a?style=for-the-badge&logo=gmail&logoColor=38bdf8" alt="Email"/></a>
</p>

I like computer vision research, and I also build AI products for companies.

In research, I like problems where the physics of images can help a model. For my MSc thesis, I trained a model on photo pairs so that its estimate of surface brightness stays steadier when the light changes. I have also scored portrait noise and texture at DXOMARK, worked on image compression, and studied when image generators copy their training images. My course projects covered colour science, 3D vision, hyperspectral imaging and eye tracking.

In industry, I built AI tools that people use at work. At Vitex, I led the AI backend of an assistant for event planners and built a reader for handwritten medical forms. Before that, I prototyped face-recognition serving at Viettel and, in a 7-person team, built face-recognition attendance at Pionero.

I live in Paris and finished an Erasmus Mundus MSc in colour and spectral imaging in September 2026. I am open to Machine Learning and Research Engineer roles.

**Best Student Paper Award (co-author), IS&T Electronic Imaging 2026. Erasmus Mundus scholarship, ranked 1st of 198. Led PlanZ's AI backend, hundreds of requests a day.**

### Research

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://tmkhang1999.github.io/CIAI/"><img src="https://tmkhang1999.github.io/images/research/ciai-thumb.jpg" alt="A dark input photo and the evenly lit surface the model recovers from it" width="100%"/></a>
      <br/><sub>MSc thesis, University of Amsterdam with 3DUniversum, 2026</sub>
      <br/><b>CIAI: keeping surface brightness steady when the light changes</b>
      <br/>One photo cannot tell a dark surface from a dim light, so models confuse them. I trained a model on photo pairs of one scene under different light, and in a matched test, surface brightness varied <b>39%</b> less.
      <br/><sub><a href="https://tmkhang1999.github.io/CIAI/">Page</a> / <a href="https://github.com/tmkhang1999/CIAI">Code</a> / <a href="https://urn.fi/urn:nbn:fi:uef-20261748">Thesis</a></sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://library.imaging.org/ei/articles/38/12/GENAI-179"><img src="https://tmkhang1999.github.io/images/research/deqa-thumb.jpg" alt="Two versions of one portrait: more texture and noise, less noise and texture" width="100%"/></a>
      <br/><sub>DXOMARK, 2025. Best Student Paper Award, IS&amp;T EI 2026</sub>
      <br/><b>Scoring portrait noise and texture one by one</b>
      <br/>Camera tests need one score for portrait noise and one for texture, but the model gave one overall score. I fine-tuned DeQA-Score for each attribute, reaching rank correlations of <b>0.91 and 0.93</b> with expert ratings, and co-authored the paper.
      <br/><sub><a href="https://library.imaging.org/ei/articles/38/12/GENAI-179">Paper</a></sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/KhoiTrant68/cfm-collapse"><img src="https://tmkhang1999.github.io/images/research/cfm-collapse-thumb2.jpg" alt="Completions of masked CIFAR-10 images, different early and identical late in training" width="100%"/></a>
      <br/><sub>With Khoi Tran (joint first authors). Two papers in preparation, aiming for TMLR and NeurIPS 2027</sub>
      <br/><b>cfm-collapse: when do image generators copy their training images?</b>
      <br/>Our two papers ask when image generators copy their training images, which matters when those images are private. In models trained on CIFAR-10, the image is chosen early in sampling, for <b>at least 88%</b> of samples.
      <br/><sub><a href="https://github.com/KhoiTrant68/cfm-collapse">Code</a></sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://tmkhang1999.github.io/HyRES-Residual-Enhanced-Hybrid-Image-Compression/"><img src="https://tmkhang1999.github.io/images/research/hyres-thumb.jpg" alt="A quality-1 JPEG base layer next to the HyRES output" width="100%"/></a>
      <br/><sub>Course project, Jean Monnet University, 2025</sub>
      <br/><b>HyRES: sharper compressed images that keep a normal JPEG inside</b>
      <br/>JPEG opens everywhere but loses detail when files are small. With Dinh Hoang Dai, I added a small neural network to a JPEG, reaching <b>2.1 dB higher quality (PSNR)</b> than JPEG at the same file size on Kodak.
      <br/><sub><a href="https://tmkhang1999.github.io/HyRES-Residual-Enhanced-Hybrid-Image-Compression/">Page</a> / <a href="https://github.com/tmkhang1999/HyRES-Residual-Enhanced-Hybrid-Image-Compression">Code</a></sub>
    </td>
  </tr>
</table>

Also: [TextMAE](https://github.com/tmkhang1999/TextMAE-Image-Compression), compressing images by sending only the important patches and a one-sentence caption (mentored by Dr. Thang Nguyen, FPT Software AI Center).

### Products for companies

<p align="center">
  <a href="https://github.com/tmkhang1999/Event-Planning-Multi-Agents"><img src="assets/planz-agents.svg" alt="Animated sketch of the three PlanZ agents: the Event Suggester classifies a request and suggests options, the Event Planner checks the budget, writes the schedule and sums up the event, and the Event Database classifies a question, writes and runs SQL, and answers in words" width="90%"/></a>
</p>

- **PlanZ, Vitex Software (2023 to 2025).** Event agencies need quick answers they can trust. I led the AI backend (LangGraph, RAG, text-to-SQL), which handled hundreds of requests a day, and cut failed agent runs from about 15% to **about 5%**.
- **Medical-form OCR, Vitex Software (2025).** Handwritten Japanese vaccination forms were typed in by hand. I fine-tuned Qwen3-VL-8B with LoRA and built a self-hosted pipeline around it (vLLM, RabbitMQ, Redis), which reads about **2,000 images an hour** into 14 fields.
- **[CV-JD Matching](https://github.com/tmkhang1999/CV-JD-Matching), Vitex Software (2025).** A tool that ranks CVs with meaning-based search and rule checks. HR used it to shortlist the **top 10** candidates per role.
- **Model serving, Viettel High Tech (2023).** I prototyped face-recognition serving with NVIDIA Triton and Kubernetes, and dynamic batching handled **about 3x** more work in internal tests.
- **Attendance by face, Pionero (2021).** In a 7-person Scrum team, I built face-recognition check-in on the existing office cameras, and waiting time fell by **70%**.

More on the [Projects page](https://tmkhang1999.github.io/projects.html).

### Tools I use

<p align="center">
  <img src="https://skillicons.dev/icons?i=python,pytorch,tensorflow,opencv,fastapi,docker,aws,postgres,redis,rabbitmq,linux,git&perline=12" alt="Python, PyTorch, TensorFlow, OpenCV, FastAPI, Docker, AWS, PostgreSQL, Redis, RabbitMQ, Linux, Git"/>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/LangGraph-1C3C3C?style=flat-square&logo=langgraph&logoColor=white" alt="LangGraph"/>
  <img src="https://img.shields.io/badge/LangChain-1C3C3C?style=flat-square&logo=langchain&logoColor=white" alt="LangChain"/>
  <img src="https://img.shields.io/badge/LangSmith-1C3C3C?style=flat-square" alt="LangSmith"/>
  <img src="https://img.shields.io/badge/Qdrant-DC244C?style=flat-square" alt="Qdrant"/>
  <img src="https://img.shields.io/badge/vLLM-30A2FF?style=flat-square" alt="vLLM"/>
  <img src="https://img.shields.io/badge/NVIDIA_Triton-76B900?style=flat-square&logo=nvidia&logoColor=white" alt="NVIDIA Triton"/>
  <img src="https://img.shields.io/badge/ONNX-005CED?style=flat-square&logo=onnx&logoColor=white" alt="ONNX"/>
  <img src="https://img.shields.io/badge/LoRA_fine--tuning-0f172a?style=flat-square" alt="LoRA fine-tuning"/>
</p>
