# Garbage Classification

## Project Overview

مشروع Deep Learning لتصنيف صور النفايات إلى 12 فئة باستخدام PyTorch. يقارن الدفتر NN وCNN وMobileNetV2، ويجرب ضبط MobileNetV2 على البيانات. مصدر الصور [Garbage Classification على Kaggle](https://www.kaggle.com/datasets/mostafaabla/garbage-classification). راجع شروط ترخيص المصدر قبل إعادة توزيع الصور.

## Features

- فحص الصور واستبعاد الملفات التالفة والتكرارات المتطابقة والتسميات المتعارضة باستخدام MD5.
- تقسيم طبقي ثابت وزيادة بيانات على التدريب فقط، مع أوزان للفئات.
- تدريب النماذج واختيار أفضل أوزان حسب دقة التحقق.
- تقارير التصنيف وMacro F1 ومصفوفات الالتباس ومنحنيات التدريب.
- توقع فئة صورة باستخدام النموذج المضبوط.

## Technologies Used

Python وPyTorch وTorchVision وNumPy وPandas وPillow وMatplotlib وSeaborn وscikit-learn وJupyterLab.

## Project Structure

```text
garbage_classification_project.ipynb  # الكود ومخرجات التشغيل
requirements.txt                     # اعتماديات التشغيل
requirements-dev.txt                 # اعتماديات فحص الدفتر
tests/smoke_check.py                  # فحص سريع ببيانات اصطناعية
outputs/                             # نتائج نصية وسجلات التدريب
data/raw/                            # صور محلية، مستبعدة من Git
```

## Installation Instructions

استخدم Python 3.13 الذي استُخدم في التشغيل المسجل. من مجلد المشروع في PowerShell

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

لتفعيل GPU، اختر نسخة PyTorch المناسبة لتعريف NVIDIA من [صفحة PyTorch الرسمية](https://pytorch.org/get-started/locally/). النسخة المستخدمة في التشغيل المسجل كانت CUDA 13.0. التشغيل على CPU متاح تلقائيًا وقد يستغرق وقتًا طويلًا.

نزّل البيانات من Kaggle وفكها بحيث يحتوي `data/raw/` على مجلد لكل فئة. أو حدد مسارها في PowerShell قبل تشغيل Jupyter

```powershell
$env:GARBAGE_DATA_DIR = "C:\datasets\garbage_classification"
```

## How to Run

```powershell
python -m jupyterlab
```

افتح `garbage_classification_project.ipynb` واختر Kernel البيئة الافتراضية، ثم شغّل جميع الخلايا. تُحفظ الأوزان في `outputs/` محليًا وتُستبعد من Git. يحتاج تنزيل أوزان ImageNet إلى الإنترنت في أول تشغيل.

لفحص مسار التنفيذ سريعًا باستخدام صور اصطناعية وأوزان عشوائية

```powershell
python -m pip install -r requirements-dev.txt
python tests/smoke_check.py
```

## Team Contribution Guide

1. أنشئ فرعًا باسم يصف التغيير.
2. عدّل الدفتر أو الوثائق، وشغّل الفحص السريع.
3. راجع مخرجات الدفتر واحذف المسارات الشخصية قبل الالتزام.
4. ارفع الفرع وافتح Pull Request يشرح التغيير ونتيجة الفحص.
5. لا تضف صور البيانات أو الأوزان أو ملفات البيئة إلى Git.
