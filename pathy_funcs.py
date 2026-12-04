"""مولّد تلقائياً — مكتبة pathy لـ APL.

مكتبة pathy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pathy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PATHY_FUNCS = {
    "باثي_أساس_مسار": "pathy.BasePath",
    "باثي_أساس_مسار_لس": "pathy.BasePath.ls",
    "باثي_أساس_مسار_يتيردير": "pathy.BasePath.iterdir",
    "باثي_ازور_بلوب_ازور": "pathy.azure.BlobAzure",
    "باثي_ازور_بلوب_ازور_احذف": "pathy.azure.BlobAzure.delete",
    "باثي_ازور_بلوب_ازور_يكسيستس": "pathy.azure.BlobAzure.exists",
    "باثي_ازور_بوكيت_ازور": "pathy.azure.BucketAzure",
    "باثي_ازور_بوكيت_ازور_احذف_بلوب": "pathy.azure.BucketAzure.delete_blob",
    "باثي_ازور_بوكيت_ازور_احذف_بلوبس": "pathy.azure.BucketAzure.delete_blobs",
    "باثي_ازور_بوكيت_ازور_انسخ_بلوب": "pathy.azure.BucketAzure.copy_blob",
    "باثي_ازور_بوكيت_ازور_جلب_بلوب": "pathy.azure.BucketAzure.get_blob",
    "باثي_ازور_بوكيت_ازور_يكسيستس": "pathy.azure.BucketAzure.exists",
    "باثي_ازور_بوكيت_كلينت_ازور": "pathy.azure.BucketClientAzure",
    "باثي_ازور_بوكيت_كلينت_ازور_إنشاء_بوكيت": "pathy.azure.BucketClientAzure.create_bucket",
    "باثي_ازور_بوكيت_كلينت_ازور_احذف_بوكيت": "pathy.azure.BucketClientAzure.delete_bucket",
    "باثي_ازور_بوكيت_كلينت_ازور_جلب_بوكيت": "pathy.azure.BucketClientAzure.get_bucket",
    "باثي_ازور_بوكيت_كلينت_ازور_ريكريت": "pathy.azure.BucketClientAzure.recreate",
    "باثي_ازور_بوكيت_كلينت_ازور_سكاندير": "pathy.azure.BucketClientAzure.scandir",
    "باثي_ازور_بوكيت_كلينت_ازور_قائمة_بلوبس": "pathy.azure.BucketClientAzure.list_blobs",
    "باثي_ازور_بوكيت_كلينت_ازور_لوكوب_بوكيت": "pathy.azure.BucketClientAzure.lookup_bucket",
    "باثي_ازور_بوكيت_كلينت_ازور_ماك_وري": "pathy.azure.BucketClientAzure.make_uri",
    "باثي_ازور_بوكيت_كلينت_ازور_يكسيستس": "pathy.azure.BucketClientAzure.exists",
    "باثي_ازور_بوكيت_ينتري_ازور": "pathy.azure.BucketEntryAzure",
    "باثي_ازور_سكان_دير_ازور": "pathy.azure.ScanDirAzure",
    "باثي_ازور_سكان_دير_ازور_سكاندير": "pathy.azure.ScanDirAzure.scandir",
    "باثي_امسح_فس_ذاكرة_مؤقتة": "pathy.clear_fs_cache",
    "باثي_باثليب_مسار_يكس": "pathy.PathlibPathEx",
    "باثي_باثليب_مسار_يكس_لس": "pathy.PathlibPathEx.ls",
    "باثي_باثمود_سبليتدريف": "pathy.pathmod.splitdrive",
    "باثي_باثمود_سبليتروت": "pathy.pathmod.splitroot",
    "باثي_باثمود_سبليتيكست": "pathy.pathmod.splitext",
    "باثي_باثمود_قسّم": "pathy.pathmod.split",
    "باثي_باثمود_يسابس": "pathy.pathmod.isabs",
    "باثي_باثي": "pathy.Pathy",
    "باثي_باثي_إلى_لوكال": "pathy.Pathy.to_local",
    "باثي_باثي_افتح": "pathy.Pathy.open",
    "باثي_باثي_تاوتش": "pathy.Pathy.touch",
    "باثي_باثي_تشمود": "pathy.Pathy.chmod",
    "باثي_باثي_جلوب": "pathy.Pathy.glob",
    "باثي_باثي_جمّع": "pathy.Pathy.group",
    "باثي_باثي_حالة": "pathy.Pathy.stat",
    "باثي_باثي_رجلوب": "pathy.Pathy.rglob",
    "باثي_باثي_رمدير": "pathy.Pathy.rmdir",
    "باثي_باثي_ريبلاك": "pathy.Pathy.replace",
    "باثي_باثي_ريدلينك": "pathy.Pathy.readlink",
    "باثي_باثي_ريسولف": "pathy.Pathy.resolve",
    "باثي_باثي_رينام": "pathy.Pathy.rename",
    "باثي_باثي_ساميفيل": "pathy.Pathy.samefile",
    "باثي_باثي_سكان_دير": "pathy.PathyScanDir",
    "باثي_باثي_سكان_دير_سكاندير": "pathy.PathyScanDir.scandir",
    "باثي_باثي_سيملينك_إلى": "pathy.Pathy.symlink_to",
    "باثي_باثي_فروم_بوكيت": "pathy.Pathy.from_bucket",
    "باثي_باثي_فلويد": "pathy.Pathy.fluid",
    "باثي_باثي_كلينت": "pathy.Pathy.client",
    "باثي_باثي_كود": "pathy.Pathy.cwd",
    "باثي_باثي_لتشمود": "pathy.Pathy.lchmod",
    "باثي_باثي_لس": "pathy.Pathy.ls",
    "باثي_باثي_لستات": "pathy.Pathy.lstat",
    "باثي_باثي_مكدير": "pathy.Pathy.mkdir",
    "باثي_باثي_هل_الأول_دخولاً": "pathy.Pathy.is_fifo",
    "باثي_باثي_هل_بلوك_ديفيك": "pathy.Pathy.is_block_device",
    "باثي_باثي_هل_حرف_ديفيك": "pathy.Pathy.is_char_device",
    "باثي_باثي_هل_دير": "pathy.Pathy.is_dir",
    "باثي_باثي_هل_سوكيت": "pathy.Pathy.is_socket",
    "باثي_باثي_هل_سيملينك": "pathy.Pathy.is_symlink",
    "باثي_باثي_هل_ماونت": "pathy.Pathy.is_mount",
    "باثي_باثي_هل_ملف": "pathy.Pathy.is_file",
    "باثي_باثي_هوم": "pathy.Pathy.home",
    "باثي_باثي_ونلينك": "pathy.Pathy.unlink",
    "باثي_باثي_ونير": "pathy.Pathy.owner",
    "باثي_باثي_يكسباندوسير": "pathy.Pathy.expanduser",
    "باثي_باثي_يكسيستس": "pathy.Pathy.exists",
    "باثي_بلوب": "pathy.Blob",
    "باثي_بلوب_FS": "pathy.BlobFS",
    "باثي_بلوب_FS_احذف": "pathy.BlobFS.delete",
    "باثي_بلوب_FS_يكسيستس": "pathy.BlobFS.exists",
    "باثي_بلوب_احذف": "pathy.Blob.delete",
    "باثي_بلوب_حالة": "pathy.BlobStat",
    "باثي_بلوب_يكسيستس": "pathy.Blob.exists",
    "باثي_بور_باثي": "pathy.PurePathy",
    "باثي_بور_باثي_اس_بوسيكس": "pathy.PurePathy.as_posix",
    "باثي_بور_باثي_ريلاتيف_إلى": "pathy.PurePathy.relative_to",
    "باثي_بور_باثي_طابق": "pathy.PurePathy.match",
    "باثي_بور_باثي_هل_ابسولوت": "pathy.PurePathy.is_absolute",
    "باثي_بور_باثي_ويث_سيجمينتس": "pathy.PurePathy.with_segments",
    "باثي_بوكيت": "pathy.Bucket",
    "باثي_بوكيت_FS": "pathy.BucketFS",
    "باثي_بوكيت_FS_احذف_بلوب": "pathy.BucketFS.delete_blob",
    "باثي_بوكيت_FS_احذف_بلوبس": "pathy.BucketFS.delete_blobs",
    "باثي_بوكيت_FS_انسخ_بلوب": "pathy.BucketFS.copy_blob",
    "باثي_بوكيت_FS_جلب_بلوب": "pathy.BucketFS.get_blob",
    "باثي_بوكيت_FS_يكسيستس": "pathy.BucketFS.exists",
    "باثي_بوكيت_احذف_بلوب": "pathy.Bucket.delete_blob",
    "باثي_بوكيت_احذف_بلوبس": "pathy.Bucket.delete_blobs",
    "باثي_بوكيت_انسخ_بلوب": "pathy.Bucket.copy_blob",
    "باثي_بوكيت_جلب_بلوب": "pathy.Bucket.get_blob",
    "باثي_بوكيت_كلينت": "pathy.BucketClient",
    "باثي_بوكيت_كلينت_FS": "pathy.BucketClientFS",
    "باثي_بوكيت_كلينت_FS_إنشاء_بوكيت": "pathy.BucketClientFS.create_bucket",
    "باثي_بوكيت_كلينت_FS_احذف_بوكيت": "pathy.BucketClientFS.delete_bucket",
    "باثي_بوكيت_كلينت_FS_افتح": "pathy.BucketClientFS.open",
    "باثي_بوكيت_كلينت_FS_جلب_بوكيت": "pathy.BucketClientFS.get_bucket",
    "باثي_بوكيت_كلينت_FS_رمدير": "pathy.BucketClientFS.rmdir",
    "باثي_بوكيت_كلينت_FS_سكاندير": "pathy.BucketClientFS.scandir",
    "باثي_بوكيت_كلينت_FS_فول_مسار": "pathy.BucketClientFS.full_path",
    "باثي_بوكيت_كلينت_FS_قائمة_بلوبس": "pathy.BucketClientFS.list_blobs",
    "باثي_بوكيت_كلينت_FS_لوكوب_بوكيت": "pathy.BucketClientFS.lookup_bucket",
    "باثي_بوكيت_كلينت_FS_ماك_وري": "pathy.BucketClientFS.make_uri",
    "باثي_بوكيت_كلينت_FS_مكدير": "pathy.BucketClientFS.mkdir",
    "باثي_بوكيت_كلينت_FS_هل_دير": "pathy.BucketClientFS.is_dir",
    "باثي_بوكيت_كلينت_FS_يكسيستس": "pathy.BucketClientFS.exists",
    "باثي_بوكيت_كلينت_إنشاء_بوكيت": "pathy.BucketClient.create_bucket",
    "باثي_بوكيت_كلينت_احذف_بوكيت": "pathy.BucketClient.delete_bucket",
    "باثي_بوكيت_كلينت_افتح": "pathy.BucketClient.open",
    "باثي_بوكيت_كلينت_جلب_بلوب": "pathy.BucketClient.get_blob",
    "باثي_بوكيت_كلينت_جلب_بوكيت": "pathy.BucketClient.get_bucket",
    "باثي_بوكيت_كلينت_رمدير": "pathy.BucketClient.rmdir",
    "باثي_بوكيت_كلينت_ريسولف": "pathy.BucketClient.resolve",
    "باثي_بوكيت_كلينت_ريكريت": "pathy.BucketClient.recreate",
    "باثي_بوكيت_كلينت_سكاندير": "pathy.BucketClient.scandir",
    "باثي_بوكيت_كلينت_قائمة_بلوبس": "pathy.BucketClient.list_blobs",
    "باثي_بوكيت_كلينت_لوكوب_بوكيت": "pathy.BucketClient.lookup_bucket",
    "باثي_بوكيت_كلينت_ماك_وري": "pathy.BucketClient.make_uri",
    "باثي_بوكيت_كلينت_مكدير": "pathy.BucketClient.mkdir",
    "باثي_بوكيت_كلينت_هل_دير": "pathy.BucketClient.is_dir",
    "باثي_بوكيت_كلينت_ونير": "pathy.BucketClient.owner",
    "باثي_بوكيت_كلينت_يكسيستس": "pathy.BucketClient.exists",
    "باثي_بوكيت_يكسيستس": "pathy.Bucket.exists",
    "باثي_بوكيت_ينتري": "pathy.BucketEntry",
    "باثي_بوكيت_ينتري_FS": "pathy.BucketEntryFS",
    "باثي_بوكيت_ينتري_حالة": "pathy.BucketEntry.stat",
    "باثي_بوكيت_ينتري_هل_دير": "pathy.BucketEntry.is_dir",
    "باثي_بوكيت_ينتري_هل_ملف": "pathy.BucketEntry.is_file",
    "باثي_بوكيت_ينتري_ينود": "pathy.BucketEntry.inode",
    "باثي_جكس_بلوب_GCS": "pathy.gcs.BlobGCS",
    "باثي_جكس_بلوب_GCS_احذف": "pathy.gcs.BlobGCS.delete",
    "باثي_جكس_بلوب_GCS_يكسيستس": "pathy.gcs.BlobGCS.exists",
    "باثي_جكس_بوكيت_GCS": "pathy.gcs.BucketGCS",
    "باثي_جكس_بوكيت_GCS_احذف_بلوب": "pathy.gcs.BucketGCS.delete_blob",
    "باثي_جكس_بوكيت_GCS_احذف_بلوبس": "pathy.gcs.BucketGCS.delete_blobs",
    "باثي_جكس_بوكيت_GCS_انسخ_بلوب": "pathy.gcs.BucketGCS.copy_blob",
    "باثي_جكس_بوكيت_GCS_جلب_بلوب": "pathy.gcs.BucketGCS.get_blob",
    "باثي_جكس_بوكيت_GCS_يكسيستس": "pathy.gcs.BucketGCS.exists",
    "باثي_جكس_بوكيت_كلينت_GCS": "pathy.gcs.BucketClientGCS",
    "باثي_جكس_بوكيت_كلينت_GCS_إنشاء_بوكيت": "pathy.gcs.BucketClientGCS.create_bucket",
    "باثي_جكس_بوكيت_كلينت_GCS_احذف_بوكيت": "pathy.gcs.BucketClientGCS.delete_bucket",
    "باثي_جكس_بوكيت_كلينت_GCS_جلب_بوكيت": "pathy.gcs.BucketClientGCS.get_bucket",
    "باثي_جكس_بوكيت_كلينت_GCS_ريكريت": "pathy.gcs.BucketClientGCS.recreate",
    "باثي_جكس_بوكيت_كلينت_GCS_سكاندير": "pathy.gcs.BucketClientGCS.scandir",
    "باثي_جكس_بوكيت_كلينت_GCS_قائمة_بلوبس": "pathy.gcs.BucketClientGCS.list_blobs",
    "باثي_جكس_بوكيت_كلينت_GCS_لوكوب_بوكيت": "pathy.gcs.BucketClientGCS.lookup_bucket",
    "باثي_جكس_بوكيت_كلينت_GCS_ماك_وري": "pathy.gcs.BucketClientGCS.make_uri",
    "باثي_جكس_بوكيت_كلينت_GCS_يكسيستس": "pathy.gcs.BucketClientGCS.exists",
    "باثي_جكس_بوكيت_ينتري_GCS": "pathy.gcs.BucketEntryGCS",
    "باثي_جكس_سكان_دير_GCS": "pathy.gcs.ScanDirGCS",
    "باثي_جكس_سكان_دير_GCS_سكاندير": "pathy.gcs.ScanDirGCS.scandir",
    "باثي_جلب_فس_ذاكرة_مؤقتة": "pathy.get_fs_cache",
    "باثي_جلب_فس_كلينت": "pathy.get_fs_client",
    "باثي_جلب_كلينت": "pathy.get_client",
    "باثي_ريجيستير_كلينت": "pathy.register_client",
    "باثي_س_3_بلوب_S_3": "pathy.s3.BlobS3",
    "باثي_س_3_بلوب_S_3_احذف": "pathy.s3.BlobS3.delete",
    "باثي_س_3_بلوب_S_3_يكسيستس": "pathy.s3.BlobS3.exists",
    "باثي_س_3_بوكيت_S_3": "pathy.s3.BucketS3",
    "باثي_س_3_بوكيت_S_3_احذف_بلوب": "pathy.s3.BucketS3.delete_blob",
    "باثي_س_3_بوكيت_S_3_احذف_بلوبس": "pathy.s3.BucketS3.delete_blobs",
    "باثي_س_3_بوكيت_S_3_انسخ_بلوب": "pathy.s3.BucketS3.copy_blob",
    "باثي_س_3_بوكيت_S_3_جلب_بلوب": "pathy.s3.BucketS3.get_blob",
    "باثي_س_3_بوكيت_S_3_يكسيستس": "pathy.s3.BucketS3.exists",
    "باثي_س_3_بوكيت_كلينت_S_3": "pathy.s3.BucketClientS3",
    "باثي_س_3_بوكيت_كلينت_S_3_إنشاء_بوكيت": "pathy.s3.BucketClientS3.create_bucket",
    "باثي_س_3_بوكيت_كلينت_S_3_احذف_بوكيت": "pathy.s3.BucketClientS3.delete_bucket",
    "باثي_س_3_بوكيت_كلينت_S_3_جلب_بوكيت": "pathy.s3.BucketClientS3.get_bucket",
    "باثي_س_3_بوكيت_كلينت_S_3_ريكريت": "pathy.s3.BucketClientS3.recreate",
    "باثي_س_3_بوكيت_كلينت_S_3_سكاندير": "pathy.s3.BucketClientS3.scandir",
    "باثي_س_3_بوكيت_كلينت_S_3_قائمة_بلوبس": "pathy.s3.BucketClientS3.list_blobs",
    "باثي_س_3_بوكيت_كلينت_S_3_لوكوب_بوكيت": "pathy.s3.BucketClientS3.lookup_bucket",
    "باثي_س_3_بوكيت_كلينت_S_3_ماك_وري": "pathy.s3.BucketClientS3.make_uri",
    "باثي_س_3_بوكيت_كلينت_S_3_يكسيستس": "pathy.s3.BucketClientS3.exists",
    "باثي_س_3_بوكيت_ينتري_S_3": "pathy.s3.BucketEntryS3",
    "باثي_س_3_سكان_دير_S_3": "pathy.s3.ScanDirS3",
    "باثي_س_3_سكان_دير_S_3_سكاندير": "pathy.s3.ScanDirS3.scandir",
    "باثي_سكان_دير_FS": "pathy.ScanDirFS",
    "باثي_سكان_دير_FS_سكاندير": "pathy.ScanDirFS.scandir",
    "باثي_ضبط_كلينت_بارامس": "pathy.set_client_params",
    "باثي_كلي_رم": "pathy.cli.rm",
    "باثي_كلي_كب": "pathy.cli.cp",
    "باثي_كلي_لس": "pathy.cli.ls",
    "باثي_كلي_مف": "pathy.cli.mv",
    "باثي_كلينت_خطأ": "pathy.ClientError",
    "باثي_وس_فس": "pathy.use_fs",
    "باثي_وس_فس_ذاكرة_مؤقتة": "pathy.use_fs_cache",
}

PATHY_CONSTS = {
    "باثي_افتراضي_بوفير_SIZE": "pathy.DEFAULT_BUFFER_SIZE",
    "باثي_سوبكلاس_ERROR": "pathy.SUBCLASS_ERROR",
}

IMPORT_MODULES = ['pathy', 'pathy.azure', 'pathy.cli', 'pathy.gcs', 'pathy.pathmod', 'pathy.s3']
IMPORT_CHECK = r"(?<![\w.])(?:pathy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PATHY_HELP = [
    "# pathy - مكتبة pathy للغة APL",
]

_PATHY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pathy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PATHY_CONSTS:
        return PATHY_CONSTS[word]
    if word in PATHY_FUNCS:
        return PATHY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PATHY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PATHY_TOKEN.sub(_pathy_replace, text)
