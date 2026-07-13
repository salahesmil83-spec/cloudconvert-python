<!-- Pull Request Template -->

## ملخّص (Arabic)
- أضف وصفًا مختصرًا للتغييرات هنا.

## Summary (English)
- Add a short summary of the changes here.

## Checklist
- [ ] لا توجد أسرار حقيقية في هذا PR (No real secrets committed)
- [ ] تشغيل الاختبارات محليًا ونجاحها (Run tests locally)
- [ ] تحديث manifest إن لزم (Update manifest.json)
- [ ] إعداد GitHub Secrets المطلوبة قبل الدمج (Configure required Secrets)

## Security notes
- Sensitive values must be provided via GitHub Secrets. Placeholders in the code use the format: `<GH_SECRET:NAME>`.

## Steps to test locally
1. git fetch origin && git checkout sisa-scaffold
2. poetry install
3. python bootstrap_sitr.py
4. poetry run pytest -q

