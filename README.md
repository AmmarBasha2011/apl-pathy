Last updated: 2026-12-04

# مكتبة pathy للغة APL

مكتبة pathy للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pathy`.

## التثبيت

```
عمار مكتبة تحميل pathy
```

أو من داخل مشروعك:

```apl
استورد pathy
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pathy`، فلازم تكون متسطبة:

```
pip install pathy
```

## الكلمات اللي بتضيفها

**194 عنصراً عربياً** (الدوال: 192، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `باثي_أساس_مسار` | `pathy.BasePath` | دالة |
| `باثي_أساس_مسار_لس` | `pathy.BasePath.ls` | دالة |
| `باثي_أساس_مسار_يتيردير` | `pathy.BasePath.iterdir` | دالة |
| `باثي_ازور_بلوب_ازور` | `pathy.azure.BlobAzure` | دالة |
| `باثي_ازور_بلوب_ازور_احذف` | `pathy.azure.BlobAzure.delete` | دالة |
| `باثي_ازور_بلوب_ازور_يكسيستس` | `pathy.azure.BlobAzure.exists` | دالة |
| `باثي_ازور_بوكيت_ازور` | `pathy.azure.BucketAzure` | دالة |
| `باثي_ازور_بوكيت_ازور_احذف_بلوب` | `pathy.azure.BucketAzure.delete_blob` | دالة |
| `باثي_ازور_بوكيت_ازور_احذف_بلوبس` | `pathy.azure.BucketAzure.delete_blobs` | دالة |
| `باثي_ازور_بوكيت_ازور_انسخ_بلوب` | `pathy.azure.BucketAzure.copy_blob` | دالة |
| `باثي_ازور_بوكيت_ازور_جلب_بلوب` | `pathy.azure.BucketAzure.get_blob` | دالة |
| `باثي_ازور_بوكيت_ازور_يكسيستس` | `pathy.azure.BucketAzure.exists` | دالة |
| `باثي_ازور_بوكيت_كلينت_ازور` | `pathy.azure.BucketClientAzure` | دالة |
| `باثي_ازور_بوكيت_كلينت_ازور_إنشاء_بوكيت` | `pathy.azure.BucketClientAzure.create_bucket` | دالة |
| `باثي_ازور_بوكيت_كلينت_ازور_احذف_بوكيت` | `pathy.azure.BucketClientAzure.delete_bucket` | دالة |
| `باثي_ازور_بوكيت_كلينت_ازور_جلب_بوكيت` | `pathy.azure.BucketClientAzure.get_bucket` | دالة |
| `باثي_ازور_بوكيت_كلينت_ازور_ريكريت` | `pathy.azure.BucketClientAzure.recreate` | دالة |
| `باثي_ازور_بوكيت_كلينت_ازور_سكاندير` | `pathy.azure.BucketClientAzure.scandir` | دالة |
| `باثي_ازور_بوكيت_كلينت_ازور_قائمة_بلوبس` | `pathy.azure.BucketClientAzure.list_blobs` | دالة |
| `باثي_ازور_بوكيت_كلينت_ازور_لوكوب_بوكيت` | `pathy.azure.BucketClientAzure.lookup_bucket` | دالة |
| `باثي_ازور_بوكيت_كلينت_ازور_ماك_وري` | `pathy.azure.BucketClientAzure.make_uri` | دالة |
| `باثي_ازور_بوكيت_كلينت_ازور_يكسيستس` | `pathy.azure.BucketClientAzure.exists` | دالة |
| `باثي_ازور_بوكيت_ينتري_ازور` | `pathy.azure.BucketEntryAzure` | دالة |
| `باثي_ازور_سكان_دير_ازور` | `pathy.azure.ScanDirAzure` | دالة |
| `باثي_ازور_سكان_دير_ازور_سكاندير` | `pathy.azure.ScanDirAzure.scandir` | دالة |
| `باثي_امسح_فس_ذاكرة_مؤقتة` | `pathy.clear_fs_cache` | دالة |
| `باثي_باثليب_مسار_يكس` | `pathy.PathlibPathEx` | دالة |
| `باثي_باثليب_مسار_يكس_لس` | `pathy.PathlibPathEx.ls` | دالة |
| `باثي_باثمود_سبليتدريف` | `pathy.pathmod.splitdrive` | دالة |
| `باثي_باثمود_سبليتروت` | `pathy.pathmod.splitroot` | دالة |
| `باثي_باثمود_سبليتيكست` | `pathy.pathmod.splitext` | دالة |
| `باثي_باثمود_قسّم` | `pathy.pathmod.split` | دالة |
| `باثي_باثمود_يسابس` | `pathy.pathmod.isabs` | دالة |
| `باثي_باثي` | `pathy.Pathy` | دالة |
| `باثي_باثي_إلى_لوكال` | `pathy.Pathy.to_local` | دالة |
| `باثي_باثي_افتح` | `pathy.Pathy.open` | دالة |
| `باثي_باثي_تاوتش` | `pathy.Pathy.touch` | دالة |
| `باثي_باثي_تشمود` | `pathy.Pathy.chmod` | دالة |
| `باثي_باثي_جلوب` | `pathy.Pathy.glob` | دالة |
| `باثي_باثي_جمّع` | `pathy.Pathy.group` | دالة |
| `باثي_باثي_حالة` | `pathy.Pathy.stat` | دالة |
| `باثي_باثي_رجلوب` | `pathy.Pathy.rglob` | دالة |
| `باثي_باثي_رمدير` | `pathy.Pathy.rmdir` | دالة |
| `باثي_باثي_ريبلاك` | `pathy.Pathy.replace` | دالة |
| `باثي_باثي_ريدلينك` | `pathy.Pathy.readlink` | دالة |
| `باثي_باثي_ريسولف` | `pathy.Pathy.resolve` | دالة |
| `باثي_باثي_رينام` | `pathy.Pathy.rename` | دالة |
| `باثي_باثي_ساميفيل` | `pathy.Pathy.samefile` | دالة |
| `باثي_باثي_سكان_دير` | `pathy.PathyScanDir` | دالة |
| `باثي_باثي_سكان_دير_سكاندير` | `pathy.PathyScanDir.scandir` | دالة |
| `باثي_باثي_سيملينك_إلى` | `pathy.Pathy.symlink_to` | دالة |
| `باثي_باثي_فروم_بوكيت` | `pathy.Pathy.from_bucket` | دالة |
| `باثي_باثي_فلويد` | `pathy.Pathy.fluid` | دالة |
| `باثي_باثي_كلينت` | `pathy.Pathy.client` | دالة |
| `باثي_باثي_كود` | `pathy.Pathy.cwd` | دالة |
| `باثي_باثي_لتشمود` | `pathy.Pathy.lchmod` | دالة |
| `باثي_باثي_لس` | `pathy.Pathy.ls` | دالة |
| `باثي_باثي_لستات` | `pathy.Pathy.lstat` | دالة |
| `باثي_باثي_مكدير` | `pathy.Pathy.mkdir` | دالة |
| `باثي_باثي_هل_الأول_دخولاً` | `pathy.Pathy.is_fifo` | دالة |
| `باثي_باثي_هل_بلوك_ديفيك` | `pathy.Pathy.is_block_device` | دالة |
| `باثي_باثي_هل_حرف_ديفيك` | `pathy.Pathy.is_char_device` | دالة |
| `باثي_باثي_هل_دير` | `pathy.Pathy.is_dir` | دالة |
| `باثي_باثي_هل_سوكيت` | `pathy.Pathy.is_socket` | دالة |
| `باثي_باثي_هل_سيملينك` | `pathy.Pathy.is_symlink` | دالة |
| `باثي_باثي_هل_ماونت` | `pathy.Pathy.is_mount` | دالة |
| `باثي_باثي_هل_ملف` | `pathy.Pathy.is_file` | دالة |
| `باثي_باثي_هوم` | `pathy.Pathy.home` | دالة |
| `باثي_باثي_ونلينك` | `pathy.Pathy.unlink` | دالة |
| `باثي_باثي_ونير` | `pathy.Pathy.owner` | دالة |
| `باثي_باثي_يكسباندوسير` | `pathy.Pathy.expanduser` | دالة |
| `باثي_باثي_يكسيستس` | `pathy.Pathy.exists` | دالة |
| `باثي_بلوب` | `pathy.Blob` | دالة |
| `باثي_بلوب_FS` | `pathy.BlobFS` | دالة |
| `باثي_بلوب_FS_احذف` | `pathy.BlobFS.delete` | دالة |
| `باثي_بلوب_FS_يكسيستس` | `pathy.BlobFS.exists` | دالة |
| `باثي_بلوب_احذف` | `pathy.Blob.delete` | دالة |
| `باثي_بلوب_حالة` | `pathy.BlobStat` | دالة |
| `باثي_بلوب_يكسيستس` | `pathy.Blob.exists` | دالة |
| `باثي_بور_باثي` | `pathy.PurePathy` | دالة |
| `باثي_بور_باثي_اس_بوسيكس` | `pathy.PurePathy.as_posix` | دالة |
| `باثي_بور_باثي_ريلاتيف_إلى` | `pathy.PurePathy.relative_to` | دالة |
| `باثي_بور_باثي_طابق` | `pathy.PurePathy.match` | دالة |
| `باثي_بور_باثي_هل_ابسولوت` | `pathy.PurePathy.is_absolute` | دالة |
| `باثي_بور_باثي_ويث_سيجمينتس` | `pathy.PurePathy.with_segments` | دالة |
| `باثي_بوكيت` | `pathy.Bucket` | دالة |
| `باثي_بوكيت_FS` | `pathy.BucketFS` | دالة |
| `باثي_بوكيت_FS_احذف_بلوب` | `pathy.BucketFS.delete_blob` | دالة |
| `باثي_بوكيت_FS_احذف_بلوبس` | `pathy.BucketFS.delete_blobs` | دالة |
| `باثي_بوكيت_FS_انسخ_بلوب` | `pathy.BucketFS.copy_blob` | دالة |
| `باثي_بوكيت_FS_جلب_بلوب` | `pathy.BucketFS.get_blob` | دالة |
| `باثي_بوكيت_FS_يكسيستس` | `pathy.BucketFS.exists` | دالة |
| `باثي_بوكيت_احذف_بلوب` | `pathy.Bucket.delete_blob` | دالة |
| `باثي_بوكيت_احذف_بلوبس` | `pathy.Bucket.delete_blobs` | دالة |
| `باثي_بوكيت_انسخ_بلوب` | `pathy.Bucket.copy_blob` | دالة |
| `باثي_بوكيت_جلب_بلوب` | `pathy.Bucket.get_blob` | دالة |
| `باثي_بوكيت_كلينت` | `pathy.BucketClient` | دالة |
| `باثي_بوكيت_كلينت_FS` | `pathy.BucketClientFS` | دالة |
| `باثي_بوكيت_كلينت_FS_إنشاء_بوكيت` | `pathy.BucketClientFS.create_bucket` | دالة |
| `باثي_بوكيت_كلينت_FS_احذف_بوكيت` | `pathy.BucketClientFS.delete_bucket` | دالة |
| `باثي_بوكيت_كلينت_FS_افتح` | `pathy.BucketClientFS.open` | دالة |
| `باثي_بوكيت_كلينت_FS_جلب_بوكيت` | `pathy.BucketClientFS.get_bucket` | دالة |
| `باثي_بوكيت_كلينت_FS_رمدير` | `pathy.BucketClientFS.rmdir` | دالة |
| `باثي_بوكيت_كلينت_FS_سكاندير` | `pathy.BucketClientFS.scandir` | دالة |
| `باثي_بوكيت_كلينت_FS_فول_مسار` | `pathy.BucketClientFS.full_path` | دالة |
| `باثي_بوكيت_كلينت_FS_قائمة_بلوبس` | `pathy.BucketClientFS.list_blobs` | دالة |
| `باثي_بوكيت_كلينت_FS_لوكوب_بوكيت` | `pathy.BucketClientFS.lookup_bucket` | دالة |
| `باثي_بوكيت_كلينت_FS_ماك_وري` | `pathy.BucketClientFS.make_uri` | دالة |
| `باثي_بوكيت_كلينت_FS_مكدير` | `pathy.BucketClientFS.mkdir` | دالة |
| `باثي_بوكيت_كلينت_FS_هل_دير` | `pathy.BucketClientFS.is_dir` | دالة |
| `باثي_بوكيت_كلينت_FS_يكسيستس` | `pathy.BucketClientFS.exists` | دالة |
| `باثي_بوكيت_كلينت_إنشاء_بوكيت` | `pathy.BucketClient.create_bucket` | دالة |
| `باثي_بوكيت_كلينت_احذف_بوكيت` | `pathy.BucketClient.delete_bucket` | دالة |
| `باثي_بوكيت_كلينت_افتح` | `pathy.BucketClient.open` | دالة |
| `باثي_بوكيت_كلينت_جلب_بلوب` | `pathy.BucketClient.get_blob` | دالة |
| `باثي_بوكيت_كلينت_جلب_بوكيت` | `pathy.BucketClient.get_bucket` | دالة |
| `باثي_بوكيت_كلينت_رمدير` | `pathy.BucketClient.rmdir` | دالة |
| `باثي_بوكيت_كلينت_ريسولف` | `pathy.BucketClient.resolve` | دالة |
| `باثي_بوكيت_كلينت_ريكريت` | `pathy.BucketClient.recreate` | دالة |
| `باثي_بوكيت_كلينت_سكاندير` | `pathy.BucketClient.scandir` | دالة |
| `باثي_بوكيت_كلينت_قائمة_بلوبس` | `pathy.BucketClient.list_blobs` | دالة |
| `باثي_بوكيت_كلينت_لوكوب_بوكيت` | `pathy.BucketClient.lookup_bucket` | دالة |
| `باثي_بوكيت_كلينت_ماك_وري` | `pathy.BucketClient.make_uri` | دالة |
| `باثي_بوكيت_كلينت_مكدير` | `pathy.BucketClient.mkdir` | دالة |
| `باثي_بوكيت_كلينت_هل_دير` | `pathy.BucketClient.is_dir` | دالة |
| `باثي_بوكيت_كلينت_ونير` | `pathy.BucketClient.owner` | دالة |
| `باثي_بوكيت_كلينت_يكسيستس` | `pathy.BucketClient.exists` | دالة |
| `باثي_بوكيت_يكسيستس` | `pathy.Bucket.exists` | دالة |
| `باثي_بوكيت_ينتري` | `pathy.BucketEntry` | دالة |
| `باثي_بوكيت_ينتري_FS` | `pathy.BucketEntryFS` | دالة |
| `باثي_بوكيت_ينتري_حالة` | `pathy.BucketEntry.stat` | دالة |
| `باثي_بوكيت_ينتري_هل_دير` | `pathy.BucketEntry.is_dir` | دالة |
| `باثي_بوكيت_ينتري_هل_ملف` | `pathy.BucketEntry.is_file` | دالة |
| `باثي_بوكيت_ينتري_ينود` | `pathy.BucketEntry.inode` | دالة |
| `باثي_جكس_بلوب_GCS` | `pathy.gcs.BlobGCS` | دالة |
| `باثي_جكس_بلوب_GCS_احذف` | `pathy.gcs.BlobGCS.delete` | دالة |
| `باثي_جكس_بلوب_GCS_يكسيستس` | `pathy.gcs.BlobGCS.exists` | دالة |
| `باثي_جكس_بوكيت_GCS` | `pathy.gcs.BucketGCS` | دالة |
| `باثي_جكس_بوكيت_GCS_احذف_بلوب` | `pathy.gcs.BucketGCS.delete_blob` | دالة |
| `باثي_جكس_بوكيت_GCS_احذف_بلوبس` | `pathy.gcs.BucketGCS.delete_blobs` | دالة |
| `باثي_جكس_بوكيت_GCS_انسخ_بلوب` | `pathy.gcs.BucketGCS.copy_blob` | دالة |
| `باثي_جكس_بوكيت_GCS_جلب_بلوب` | `pathy.gcs.BucketGCS.get_blob` | دالة |
| `باثي_جكس_بوكيت_GCS_يكسيستس` | `pathy.gcs.BucketGCS.exists` | دالة |
| `باثي_جكس_بوكيت_كلينت_GCS` | `pathy.gcs.BucketClientGCS` | دالة |
| `باثي_جكس_بوكيت_كلينت_GCS_إنشاء_بوكيت` | `pathy.gcs.BucketClientGCS.create_bucket` | دالة |
| `باثي_جكس_بوكيت_كلينت_GCS_احذف_بوكيت` | `pathy.gcs.BucketClientGCS.delete_bucket` | دالة |
| `باثي_جكس_بوكيت_كلينت_GCS_جلب_بوكيت` | `pathy.gcs.BucketClientGCS.get_bucket` | دالة |
| `باثي_جكس_بوكيت_كلينت_GCS_ريكريت` | `pathy.gcs.BucketClientGCS.recreate` | دالة |
| `باثي_جكس_بوكيت_كلينت_GCS_سكاندير` | `pathy.gcs.BucketClientGCS.scandir` | دالة |
| `باثي_جكس_بوكيت_كلينت_GCS_قائمة_بلوبس` | `pathy.gcs.BucketClientGCS.list_blobs` | دالة |
| `باثي_جكس_بوكيت_كلينت_GCS_لوكوب_بوكيت` | `pathy.gcs.BucketClientGCS.lookup_bucket` | دالة |
| `باثي_جكس_بوكيت_كلينت_GCS_ماك_وري` | `pathy.gcs.BucketClientGCS.make_uri` | دالة |
| `باثي_جكس_بوكيت_كلينت_GCS_يكسيستس` | `pathy.gcs.BucketClientGCS.exists` | دالة |
| `باثي_جكس_بوكيت_ينتري_GCS` | `pathy.gcs.BucketEntryGCS` | دالة |
| `باثي_جكس_سكان_دير_GCS` | `pathy.gcs.ScanDirGCS` | دالة |
| `باثي_جكس_سكان_دير_GCS_سكاندير` | `pathy.gcs.ScanDirGCS.scandir` | دالة |
| `باثي_جلب_فس_ذاكرة_مؤقتة` | `pathy.get_fs_cache` | دالة |
| `باثي_جلب_فس_كلينت` | `pathy.get_fs_client` | دالة |
| `باثي_جلب_كلينت` | `pathy.get_client` | دالة |
| `باثي_ريجيستير_كلينت` | `pathy.register_client` | دالة |
| `باثي_س_3_بلوب_S_3` | `pathy.s3.BlobS3` | دالة |
| `باثي_س_3_بلوب_S_3_احذف` | `pathy.s3.BlobS3.delete` | دالة |
| `باثي_س_3_بلوب_S_3_يكسيستس` | `pathy.s3.BlobS3.exists` | دالة |
| `باثي_س_3_بوكيت_S_3` | `pathy.s3.BucketS3` | دالة |
| `باثي_س_3_بوكيت_S_3_احذف_بلوب` | `pathy.s3.BucketS3.delete_blob` | دالة |
| `باثي_س_3_بوكيت_S_3_احذف_بلوبس` | `pathy.s3.BucketS3.delete_blobs` | دالة |
| `باثي_س_3_بوكيت_S_3_انسخ_بلوب` | `pathy.s3.BucketS3.copy_blob` | دالة |
| `باثي_س_3_بوكيت_S_3_جلب_بلوب` | `pathy.s3.BucketS3.get_blob` | دالة |
| `باثي_س_3_بوكيت_S_3_يكسيستس` | `pathy.s3.BucketS3.exists` | دالة |
| `باثي_س_3_بوكيت_كلينت_S_3` | `pathy.s3.BucketClientS3` | دالة |
| `باثي_س_3_بوكيت_كلينت_S_3_إنشاء_بوكيت` | `pathy.s3.BucketClientS3.create_bucket` | دالة |
| `باثي_س_3_بوكيت_كلينت_S_3_احذف_بوكيت` | `pathy.s3.BucketClientS3.delete_bucket` | دالة |
| `باثي_س_3_بوكيت_كلينت_S_3_جلب_بوكيت` | `pathy.s3.BucketClientS3.get_bucket` | دالة |
| `باثي_س_3_بوكيت_كلينت_S_3_ريكريت` | `pathy.s3.BucketClientS3.recreate` | دالة |
| `باثي_س_3_بوكيت_كلينت_S_3_سكاندير` | `pathy.s3.BucketClientS3.scandir` | دالة |
| `باثي_س_3_بوكيت_كلينت_S_3_قائمة_بلوبس` | `pathy.s3.BucketClientS3.list_blobs` | دالة |
| `باثي_س_3_بوكيت_كلينت_S_3_لوكوب_بوكيت` | `pathy.s3.BucketClientS3.lookup_bucket` | دالة |
| `باثي_س_3_بوكيت_كلينت_S_3_ماك_وري` | `pathy.s3.BucketClientS3.make_uri` | دالة |
| `باثي_س_3_بوكيت_كلينت_S_3_يكسيستس` | `pathy.s3.BucketClientS3.exists` | دالة |
| `باثي_س_3_بوكيت_ينتري_S_3` | `pathy.s3.BucketEntryS3` | دالة |
| `باثي_س_3_سكان_دير_S_3` | `pathy.s3.ScanDirS3` | دالة |
| `باثي_س_3_سكان_دير_S_3_سكاندير` | `pathy.s3.ScanDirS3.scandir` | دالة |
| `باثي_سكان_دير_FS` | `pathy.ScanDirFS` | دالة |
| `باثي_سكان_دير_FS_سكاندير` | `pathy.ScanDirFS.scandir` | دالة |
| `باثي_ضبط_كلينت_بارامس` | `pathy.set_client_params` | دالة |
| `باثي_كلي_رم` | `pathy.cli.rm` | دالة |
| `باثي_كلي_كب` | `pathy.cli.cp` | دالة |
| `باثي_كلي_لس` | `pathy.cli.ls` | دالة |
| `باثي_كلي_مف` | `pathy.cli.mv` | دالة |
| `باثي_كلينت_خطأ` | `pathy.ClientError` | دالة |
| `باثي_وس_فس` | `pathy.use_fs` | دالة |
| `باثي_وس_فس_ذاكرة_مؤقتة` | `pathy.use_fs_cache` | دالة |
| `باثي_افتراضي_بوفير_SIZE` | `pathy.DEFAULT_BUFFER_SIZE` | ثابت |
| `باثي_سوبكلاس_ERROR` | `pathy.SUBCLASS_ERROR` | ثابت |
