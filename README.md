Last updated: 2026-12-06

# مكتبة aioaws للغة APL

مكتبة aioaws للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `aioaws`.

## التثبيت

```
عمار مكتبة تحميل aioaws
```

أو من داخل مشروعك:

```apl
استورد aioaws
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `aioaws`، فلازم تكون متسطبة:

```
pip install aioaws
```

## الكلمات اللي بتضيفها

**61 عنصراً عربياً** (الدوال: 55، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يوس_س_3_S_3_إعداد` | `aioaws.s3.S3Config` | دالة |
| `يوس_س_3_S_3_كلينت` | `aioaws.s3.S3Client` | دالة |
| `يوس_س_3_S_3_كلينت_احذف` | `aioaws.s3.S3Client.delete` | دالة |
| `يوس_س_3_S_3_كلينت_احذف_ريكورسيف` | `aioaws.s3.S3Client.delete_recursive` | دالة |
| `يوس_س_3_S_3_كلينت_دونلود` | `aioaws.s3.S3Client.download` | دالة |
| `يوس_س_3_S_3_كلينت_سيجنيد_دونلود_ورل` | `aioaws.s3.S3Client.signed_download_url` | دالة |
| `يوس_س_3_S_3_كلينت_سيجنيد_وبلود_ورل` | `aioaws.s3.S3Client.signed_upload_url` | دالة |
| `يوس_س_3_S_3_كلينت_قائمة` | `aioaws.s3.S3Client.list` | دالة |
| `يوس_س_3_S_3_كلينت_وبلود` | `aioaws.s3.S3Client.upload` | دالة |
| `يوس_س_3_S_3_ملف` | `aioaws.s3.S3File` | دالة |
| `يوس_س_3_S_3_ملف_ضبط_تس_نو` | `aioaws.s3.S3File.set_ts_now` | دالة |
| `يوس_س_3_إلى_مفتاح` | `aioaws.s3.to_key` | دالة |
| `يوس_س_3_الياس_جينيراتور` | `aioaws.s3.alias_generator` | دالة |
| `يوس_سقس_AWS_اوث_إعداد` | `aioaws.sqs.AWSAuthConfig` | دالة |
| `يوس_سقس_SQS_كلينت` | `aioaws.sqs.SQSClient` | دالة |
| `يوس_سقس_SQS_كلينت_احذف_ميساج` | `aioaws.sqs.SQSClient.delete_message` | دالة |
| `يوس_سقس_SQS_كلينت_بول` | `aioaws.sqs.SQSClient.poll` | دالة |
| `يوس_سقس_SQS_كلينت_تشانج_فيسيبيليتي` | `aioaws.sqs.SQSClient.change_visibility` | دالة |
| `يوس_سقس_SQS_ميساج` | `aioaws.sqs.SQSMessage` | دالة |
| `يوس_سقس_إنشاء_سقس_كلينت` | `aioaws.sqs.create_sqs_client` | دالة |
| `يوس_سقس_بول_إعداد` | `aioaws.sqs.PollConfig` | دالة |
| `يوس_سنس_جلب_ريساورسيس` | `aioaws.sns.get_resources` | دالة |
| `يوس_سنس_جلب_ميساج` | `aioaws.sns.get_message` | دالة |
| `يوس_سنس_سنس_بيلود` | `aioaws.sns.SnsPayload` | دالة |
| `يوس_سنس_سنس_بيلود_أساس_64_سيجناتور` | `aioaws.sns.SnsPayload.base64_signature` | دالة |
| `يوس_سنس_سنس_ويبهوك_خطأ` | `aioaws.sns.SnsWebhookError` | دالة |
| `يوس_سنس_فيريفي_سيجناتور` | `aioaws.sns.verify_signature` | دالة |
| `يوس_سنس_فيريفي_ويبهوك` | `aioaws.sns.verify_webhook` | دالة |
| `يوس_سيس_اس_ريسيبينت` | `aioaws.ses.as_recipient` | دالة |
| `يوس_سيس_بريبار_اتاتشمينت` | `aioaws.ses.prepare_attachment` | دالة |
| `يوس_سيس_سيس_إعداد` | `aioaws.ses.SesConfig` | دالة |
| `يوس_سيس_سيس_اتاتشمينت` | `aioaws.ses.SesAttachment` | دالة |
| `يوس_سيس_سيس_ريسيبينت` | `aioaws.ses.SesRecipient` | دالة |
| `يوس_سيس_سيس_ريسيبينت_ديسبلي` | `aioaws.ses.SesRecipient.display` | دالة |
| `يوس_سيس_سيس_كلينت` | `aioaws.ses.SesClient` | دالة |
| `يوس_سيس_سيس_كلينت_سيند_راو_يميل` | `aioaws.ses.SesClient.send_raw_email` | دالة |
| `يوس_سيس_سيس_كلينت_سيند_يميل` | `aioaws.ses.SesClient.send_email` | دالة |
| `يوس_سيس_سيس_ويبهوك_معلومات` | `aioaws.ses.SesWebhookInfo` | دالة |
| `يوس_سيس_سيس_ويبهوك_معلومات_بويلد` | `aioaws.ses.SesWebhookInfo.build` | دالة |
| `يوس_كور_AWSV_4_اوث_فلو` | `aioaws.core.AWSV4AuthFlow` | دالة |
| `يوس_كور_AWSV_4_اوث_فلو_اوث_فلو` | `aioaws.core.AWSV4AuthFlow.auth_flow` | دالة |
| `يوس_كور_AW_سف_4_اوث` | `aioaws.core.AWSv4Auth` | دالة |
| `يوس_كور_AW_سف_4_اوث_اوث_هيديرس` | `aioaws.core.AWSv4Auth.auth_headers` | دالة |
| `يوس_كور_AW_سف_4_اوث_اوس_4_سيجن_نص` | `aioaws.core.AWSv4Auth.aws4_sign_string` | دالة |
| `يوس_كور_AW_سف_4_اوث_اوس_4_سيجناتور` | `aioaws.core.AWSv4Auth.aws4_signature` | دالة |
| `يوس_كور_AW_سف_4_اوث_اوس_4_كريدينتيال` | `aioaws.core.AWSv4Auth.aws4_credential` | دالة |
| `يوس_كور_اوس_كلينت` | `aioaws.core.AwsClient` | دالة |
| `يوس_كور_اوس_كلينت_أضف_سيجنيد_دونلود_بارامس` | `aioaws.core.AwsClient.add_signed_download_params` | دالة |
| `يوس_كور_اوس_كلينت_بوست` | `aioaws.core.AwsClient.post` | دالة |
| `يوس_كور_اوس_كلينت_جلب` | `aioaws.core.AwsClient.get` | دالة |
| `يوس_كور_اوس_كلينت_راو_بوست` | `aioaws.core.AwsClient.raw_post` | دالة |
| `يوس_كور_اوس_كلينت_ريكويست` | `aioaws.core.AwsClient.request` | دالة |
| `يوس_كور_اوس_كلينت_سيجنيد_وبلود_فيلدس` | `aioaws.core.AwsClient.signed_upload_fields` | دالة |
| `يوس_كور_اوس_كلينت_وبلود_يكسترا_كونديتيونس` | `aioaws.core.AwsClient.upload_extra_conditions` | دالة |
| `يوس_كور_ريكويست_خطأ` | `aioaws.core.RequestError` | دالة |
| `يوس_س_3_TYPE_تشيكينج` | `aioaws.s3.TYPE_CHECKING` | ثابت |
| `يوس_سقس_MAX_فيسيبيليتي_مهلة` | `aioaws.sqs.MAX_VISIBILITY_TIMEOUT` | ثابت |
| `يوس_سيس_TYPE_تشيكينج` | `aioaws.ses.TYPE_CHECKING` | ثابت |
| `يوس_فيرسيون` | `aioaws.VERSION` | ثابت |
| `يوس_فيرسيون_فيرسيون` | `aioaws.version.VERSION` | ثابت |
| `يوس_كور_TYPE_تشيكينج` | `aioaws.core.TYPE_CHECKING` | ثابت |
