"""مولّد تلقائياً — مكتبة aioaws لـ APL.

مكتبة aioaws للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aioaws، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AIOAWS_FUNCS = {
    "يوس_س_3_S_3_إعداد": "aioaws.s3.S3Config",
    "يوس_س_3_S_3_كلينت": "aioaws.s3.S3Client",
    "يوس_س_3_S_3_كلينت_احذف": "aioaws.s3.S3Client.delete",
    "يوس_س_3_S_3_كلينت_احذف_ريكورسيف": "aioaws.s3.S3Client.delete_recursive",
    "يوس_س_3_S_3_كلينت_دونلود": "aioaws.s3.S3Client.download",
    "يوس_س_3_S_3_كلينت_سيجنيد_دونلود_ورل": "aioaws.s3.S3Client.signed_download_url",
    "يوس_س_3_S_3_كلينت_سيجنيد_وبلود_ورل": "aioaws.s3.S3Client.signed_upload_url",
    "يوس_س_3_S_3_كلينت_قائمة": "aioaws.s3.S3Client.list",
    "يوس_س_3_S_3_كلينت_وبلود": "aioaws.s3.S3Client.upload",
    "يوس_س_3_S_3_ملف": "aioaws.s3.S3File",
    "يوس_س_3_S_3_ملف_ضبط_تس_نو": "aioaws.s3.S3File.set_ts_now",
    "يوس_س_3_إلى_مفتاح": "aioaws.s3.to_key",
    "يوس_س_3_الياس_جينيراتور": "aioaws.s3.alias_generator",
    "يوس_سقس_AWS_اوث_إعداد": "aioaws.sqs.AWSAuthConfig",
    "يوس_سقس_SQS_كلينت": "aioaws.sqs.SQSClient",
    "يوس_سقس_SQS_كلينت_احذف_ميساج": "aioaws.sqs.SQSClient.delete_message",
    "يوس_سقس_SQS_كلينت_بول": "aioaws.sqs.SQSClient.poll",
    "يوس_سقس_SQS_كلينت_تشانج_فيسيبيليتي": "aioaws.sqs.SQSClient.change_visibility",
    "يوس_سقس_SQS_ميساج": "aioaws.sqs.SQSMessage",
    "يوس_سقس_إنشاء_سقس_كلينت": "aioaws.sqs.create_sqs_client",
    "يوس_سقس_بول_إعداد": "aioaws.sqs.PollConfig",
    "يوس_سنس_جلب_ريساورسيس": "aioaws.sns.get_resources",
    "يوس_سنس_جلب_ميساج": "aioaws.sns.get_message",
    "يوس_سنس_سنس_بيلود": "aioaws.sns.SnsPayload",
    "يوس_سنس_سنس_بيلود_أساس_64_سيجناتور": "aioaws.sns.SnsPayload.base64_signature",
    "يوس_سنس_سنس_ويبهوك_خطأ": "aioaws.sns.SnsWebhookError",
    "يوس_سنس_فيريفي_سيجناتور": "aioaws.sns.verify_signature",
    "يوس_سنس_فيريفي_ويبهوك": "aioaws.sns.verify_webhook",
    "يوس_سيس_اس_ريسيبينت": "aioaws.ses.as_recipient",
    "يوس_سيس_بريبار_اتاتشمينت": "aioaws.ses.prepare_attachment",
    "يوس_سيس_سيس_إعداد": "aioaws.ses.SesConfig",
    "يوس_سيس_سيس_اتاتشمينت": "aioaws.ses.SesAttachment",
    "يوس_سيس_سيس_ريسيبينت": "aioaws.ses.SesRecipient",
    "يوس_سيس_سيس_ريسيبينت_ديسبلي": "aioaws.ses.SesRecipient.display",
    "يوس_سيس_سيس_كلينت": "aioaws.ses.SesClient",
    "يوس_سيس_سيس_كلينت_سيند_راو_يميل": "aioaws.ses.SesClient.send_raw_email",
    "يوس_سيس_سيس_كلينت_سيند_يميل": "aioaws.ses.SesClient.send_email",
    "يوس_سيس_سيس_ويبهوك_معلومات": "aioaws.ses.SesWebhookInfo",
    "يوس_سيس_سيس_ويبهوك_معلومات_بويلد": "aioaws.ses.SesWebhookInfo.build",
    "يوس_كور_AWSV_4_اوث_فلو": "aioaws.core.AWSV4AuthFlow",
    "يوس_كور_AWSV_4_اوث_فلو_اوث_فلو": "aioaws.core.AWSV4AuthFlow.auth_flow",
    "يوس_كور_AW_سف_4_اوث": "aioaws.core.AWSv4Auth",
    "يوس_كور_AW_سف_4_اوث_اوث_هيديرس": "aioaws.core.AWSv4Auth.auth_headers",
    "يوس_كور_AW_سف_4_اوث_اوس_4_سيجن_نص": "aioaws.core.AWSv4Auth.aws4_sign_string",
    "يوس_كور_AW_سف_4_اوث_اوس_4_سيجناتور": "aioaws.core.AWSv4Auth.aws4_signature",
    "يوس_كور_AW_سف_4_اوث_اوس_4_كريدينتيال": "aioaws.core.AWSv4Auth.aws4_credential",
    "يوس_كور_اوس_كلينت": "aioaws.core.AwsClient",
    "يوس_كور_اوس_كلينت_أضف_سيجنيد_دونلود_بارامس": "aioaws.core.AwsClient.add_signed_download_params",
    "يوس_كور_اوس_كلينت_بوست": "aioaws.core.AwsClient.post",
    "يوس_كور_اوس_كلينت_جلب": "aioaws.core.AwsClient.get",
    "يوس_كور_اوس_كلينت_راو_بوست": "aioaws.core.AwsClient.raw_post",
    "يوس_كور_اوس_كلينت_ريكويست": "aioaws.core.AwsClient.request",
    "يوس_كور_اوس_كلينت_سيجنيد_وبلود_فيلدس": "aioaws.core.AwsClient.signed_upload_fields",
    "يوس_كور_اوس_كلينت_وبلود_يكسترا_كونديتيونس": "aioaws.core.AwsClient.upload_extra_conditions",
    "يوس_كور_ريكويست_خطأ": "aioaws.core.RequestError",
}

AIOAWS_CONSTS = {
    "يوس_س_3_TYPE_تشيكينج": "aioaws.s3.TYPE_CHECKING",
    "يوس_سقس_MAX_فيسيبيليتي_مهلة": "aioaws.sqs.MAX_VISIBILITY_TIMEOUT",
    "يوس_سيس_TYPE_تشيكينج": "aioaws.ses.TYPE_CHECKING",
    "يوس_فيرسيون": "aioaws.VERSION",
    "يوس_فيرسيون_فيرسيون": "aioaws.version.VERSION",
    "يوس_كور_TYPE_تشيكينج": "aioaws.core.TYPE_CHECKING",
}

IMPORT_MODULES = ['aioaws', 'aioaws.core', 'aioaws.s3', 'aioaws.ses', 'aioaws.sns', 'aioaws.sqs', 'aioaws.version']
IMPORT_CHECK = r"(?<![\w.])(?:aioaws)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AIOAWS_HELP = [
    "# aioaws - مكتبة aioaws للغة APL",
]

_AIOAWS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aioaws_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AIOAWS_CONSTS:
        return AIOAWS_CONSTS[word]
    if word in AIOAWS_FUNCS:
        return AIOAWS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AIOAWS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AIOAWS_TOKEN.sub(_aioaws_replace, text)
