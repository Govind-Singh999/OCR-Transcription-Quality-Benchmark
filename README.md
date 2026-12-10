# OCR Transcription Quality Benchmark | CER & WER

**GOVIND AI LABS — Govind Singh Kushwah**

Measure character and word error rates against explicit reference transcriptions.

Independent AI-assisted Python standard-library prototype. No external services or copied upstream source, models, datasets or assets.

## Run

```sh
python ocr_metrics.py examples/input.json
python -m unittest discover -s tests -v
```

## Evidence

10 local unit tests passed on Python 3.13.5; synthetic CLI example executed successfully. See TEST_REPORT.txt and examples/output.json. Remote CI not executed.

## Scope and limitations

NFC-normalized, case-sensitive character distance and whitespace-token word distance. Empty reference denominators return null. Not an OCR engine; no image processing or actual OCR accuracy claim.

## Research references and license

- [PaddlePaddle/PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR) — reported license: Apache-2.0; research context only.
- [alibaba/SmartResume](https://github.com/alibaba/SmartResume) — reported license: Apache-2.0; research context only.

Original contribution: MIT, as authorized by the repository owner. No third-party license is changed.


## Discoverability

Measure character error rate and word error rate against explicit reference transcriptions. Offline OCR evaluation with reproducible synthetic examples.

Topics: ocr, evaluation, document-processing, python, ocr-evaluation, character-error-rate, word-error-rate, text-recognition, govind-ai-labs, open-source.

Original contribution: MIT (see LICENSE). Upstream licenses and attribution remain unchanged.
