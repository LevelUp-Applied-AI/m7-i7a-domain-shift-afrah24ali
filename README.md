# Module 7 Week A — Integration Task: Domain-Shift Analysis

Apply your fine-tuned classifier (from Lab 7A, hosted on Hugging Face Hub) to the tech / entertainment news corpus and analyze the domain-shift behavior.

Full instructions: see the **Integration Task 7A guide** linked in TalentLMS.

## Quick start

```bash
pip install -r requirements.txt
cp .env.example .env       # then edit MODEL_HUB_ID
make smoke                 # CI substitute model on 5-row fixture
make apply                 # your real model on full 1,033-row tech-news corpus
```

## TODO for learner — fill these in before submitting

- **Hugging Face Hub model URL:** _(paste your HF Hub model URL here, e.g. `https://huggingface.co/afrahali25/model`)_
- **Reproducibility command:** `cp .env.example .env
# then set MODEL_HUB_ID=afrahali25/model
pip install -r requirements.txt
make apply`.
- **What the model was trained on and why we're applying it here:**
  _The model used in this task is a DistilBERT- based sentiment classifier fine-tuned on app review data.The training data consists of user-generated reviwes that express  explicit sentiment such as satisfaction, complaints, or feature requests. Because the sentiment signals in this domain are usually direct and opinionated, the model learns strong associations between emotional words and sentiment labels.
  In this integration task, the same model is applied to a different domain: tech and entertainment news articles. Unlike app reviews, news text is mostly factual, descriptive, and often neutral in tone. This creates a domain shift problem where the patterns learned during training do not reliably transfer to the new domain. The goal of this evaluation is to analyze how the model behaves under this shift, especially in terms of prediction bias, confidence calibration, and misclassification patterns.
_

## Submission

Open a PR from `integration-7a-domain-shift` into `main`. Paste the PR URL into TalentLMS → Module 7 → Integration Task 7A.

---

## License

This repository is provided for educational use only. See [LICENSE](LICENSE) for terms.

You may clone and modify this repository for personal learning and practice, and reference code you wrote here in your professional portfolio. Redistribution outside this course is not permitted.
