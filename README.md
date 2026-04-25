# ZenAI

Minimal free-tier ML stack with Datadog monitoring.

```mermaid
flowchart TD
    GH["**1. GitHub repo + Actions**
    Store pipeline code & steps
    Push to main → SSH trigger
    2,000 min/mo · always free"]

    NEON["**Neon Postgres**
    ZenML metadata store
    Tracks runs, steps, artifacts
    0.5 GB · free forever"]

    EC2["**2. EC2 t2.micro — ZenML + training**
    ZenML server + pipeline runner
    scikit-learn / PyTorch (CPU)
    750 hr/mo · 12 months free"]

    EBS["**3. EBS volume — model artifact store**
    Trained model saved to disk
    30 GB free · 12 months"]

    LAMBDA["**4. AWS Lambda — model serving**
    Load model · return predictions via API Gateway
    Custom metrics: latency, request count
    1M req/mo · always free"]

    DD["**5. Datadog — unified monitoring**
    EC2: CPU · memory · disk · ZenML training health
    Lambda: invocations · errors · cold starts · duration
    ML metrics: inference latency · prediction request count"]

    GH -->|SSH trigger| EC2
    NEON -. metadata .-> EC2
    EC2 -->|save model| EBS
    EBS -->|load model| LAMBDA
    EC2 -->|Datadog Agent| DD
    LAMBDA -->|DD Lambda Extension| DD
```

## Architecture

A 5-step pipeline that stays within free-tier limits across AWS, GitHub, Neon, and Datadog.

| Step | Component | Role | Free tier |
|------|-----------|------|-----------|
| 1 | **GitHub repo + Actions** | Store pipeline code & steps; push to main triggers SSH run | 2,000 min/mo |
| 2 | **EC2 t2.micro** | ZenML server + pipeline runner; scikit-learn / PyTorch (CPU) | 750 hr/mo · 12 months |
| 2 | **Neon Postgres** | ZenML metadata store — tracks runs, steps, artifacts | 0.5 GB forever |
| 3 | **EBS volume** | Trained model artifact store | 30 GB · 12 months |
| 4 | **AWS Lambda + API Gateway** | Load model and return predictions; emits latency and request-count metrics | 1M req/mo |
| 5 | **Datadog** | Unified monitoring: EC2 dashboards, Lambda dashboards, custom ML metrics | Free tier |

## Monitoring

- **EC2 dashboard** — CPU, memory, disk, ZenML training health (via Datadog Agent)
- **Lambda dashboard** — invocations, errors, cold starts, duration (via Datadog Lambda Extension)
- **Custom ML metrics** — inference latency, prediction request count
