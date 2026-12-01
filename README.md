# مكتبة bitstring للغة APL

سلاسل البت. كلمات عربية للغة APL تلف حزمة Python الحقيقية `bitstring`.

## التثبيت

```
عمار مكتبة تحميل bitstring
```

أو من داخل مشروعك:

```apl
استورد bitstring
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `bitstring`، فلازم تكون متسطبة:

```
pip install bitstring
```

## الكلمات اللي بتضيفها

**183 عنصراً عربياً** (الدوال: 176، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بت_سترنج_اري_اري` | `bitstring.array_.Array` | دالة |
| `بت_سترنج_اري_اري_أدرج` | `bitstring.array_.Array.insert` | دالة |
| `بت_سترنج_اري_اري_ألحق` | `bitstring.array_.Array.append` | دالة |
| `بت_سترنج_اري_اري_إلى_بايتات` | `bitstring.array_.Array.to_bytes` | دالة |
| `بت_سترنج_اري_اري_إلى_قائمة` | `bitstring.array_.Array.to_list` | دالة |
| `بت_سترنج_اري_اري_إلى_ملف` | `bitstring.array_.Array.to_file` | دالة |
| `بت_سترنج_اري_اري_استيب` | `bitstring.array_.Array.astype` | دالة |
| `بت_سترنج_اري_اري_اسحب` | `bitstring.array_.Array.pop` | دالة |
| `بت_سترنج_اري_اري_اعكس` | `bitstring.array_.Array.reverse` | دالة |
| `بت_سترنج_اري_اري_ب` | `bitstring.array_.Array.pp` | دالة |
| `بت_سترنج_اري_اري_بيتيسواب` | `bitstring.array_.Array.byteswap` | دالة |
| `بت_سترنج_اري_اري_توبيتيس` | `bitstring.array_.Array.tobytes` | دالة |
| `بت_سترنج_اري_اري_توفيل` | `bitstring.array_.Array.tofile` | دالة |
| `بت_سترنج_اري_اري_توليست` | `bitstring.array_.Array.tolist` | دالة |
| `بت_سترنج_اري_اري_عدد` | `bitstring.array_.Array.count` | دالة |
| `بت_سترنج_اري_اري_فروم_بايتات` | `bitstring.array_.Array.from_bytes` | دالة |
| `بت_سترنج_اري_اري_فروم_زيروس` | `bitstring.array_.Array.from_zeros` | دالة |
| `بت_سترنج_اري_اري_فروم_ملف` | `bitstring.array_.Array.from_file` | دالة |
| `بت_سترنج_اري_اري_مدّد` | `bitstring.array_.Array.extend` | دالة |
| `بت_سترنج_اري_اري_يكوالس` | `bitstring.array_.Array.equals` | دالة |
| `بت_سترنج_بيتاري_بيت_اري` | `bitstring.bitarray_.BitArray` | دالة |
| `بت_سترنج_بيتاري_بيت_اري_أدرج` | `bitstring.bitarray_.BitArray.insert` | دالة |
| `بت_سترنج_بيتاري_بيت_اري_ألحق` | `bitstring.bitarray_.BitArray.append` | دالة |
| `بت_سترنج_بيتاري_بيت_اري_إلى_تيبس` | `bitstring.bitarray_.BitArray.to_tibs` | دالة |
| `بت_سترنج_بيتاري_بيت_اري_إلى_يموتابل` | `bitstring.bitarray_.BitArray.to_immutable` | دالة |
| `بت_سترنج_بيتاري_بيت_اري_اعكس` | `bitstring.bitarray_.BitArray.reverse` | دالة |
| `بت_سترنج_بيتاري_بيت_اري_امسح` | `bitstring.bitarray_.BitArray.clear` | دالة |
| `بت_سترنج_بيتاري_بيت_اري_انسخ` | `bitstring.bitarray_.BitArray.copy` | دالة |
| `بت_سترنج_بيتاري_بيت_اري_بريبيند` | `bitstring.bitarray_.BitArray.prepend` | دالة |
| `بت_سترنج_بيتاري_بيت_اري_بيتيسواب` | `bitstring.bitarray_.BitArray.byteswap` | دالة |
| `بت_سترنج_بيتاري_بيت_اري_رور` | `bitstring.bitarray_.BitArray.ror` | دالة |
| `بت_سترنج_بيتاري_بيت_اري_رول` | `bitstring.bitarray_.BitArray.rol` | دالة |
| `بت_سترنج_بيتاري_بيت_اري_ريبلاك` | `bitstring.bitarray_.BitArray.replace` | دالة |
| `بت_سترنج_بيتاري_بيت_اري_ضبط` | `bitstring.bitarray_.BitArray.set` | دالة |
| `بت_سترنج_بيتاري_بيت_اري_فروم_بايتات` | `bitstring.bitarray_.BitArray.from_bytes` | دالة |
| `بت_سترنج_بيتاري_بيت_اري_فروم_بولس` | `bitstring.bitarray_.BitArray.from_bools` | دالة |
| `بت_سترنج_بيتاري_بيت_اري_فروم_تيبس` | `bitstring.bitarray_.BitArray.from_tibs` | دالة |
| `بت_سترنج_بيتاري_بيت_اري_فروم_جوينيد` | `bitstring.bitarray_.BitArray.from_joined` | دالة |
| `بت_سترنج_بيتاري_بيت_اري_فروم_دتيب` | `bitstring.bitarray_.BitArray.from_dtype` | دالة |
| `بت_سترنج_بيتاري_بيت_اري_فروم_زيروس` | `bitstring.bitarray_.BitArray.from_zeros` | دالة |
| `بت_سترنج_بيتاري_بيت_اري_فروم_ملف` | `bitstring.bitarray_.BitArray.from_file` | دالة |
| `بت_سترنج_بيتاري_بيت_اري_فروم_نص` | `bitstring.bitarray_.BitArray.from_string` | دالة |
| `بت_سترنج_بيتاري_بيت_اري_فروم_ونيس` | `bitstring.bitarray_.BitArray.from_ones` | دالة |
| `بت_سترنج_بيتاري_بيت_اري_وفيروريت` | `bitstring.bitarray_.BitArray.overwrite` | دالة |
| `بت_سترنج_بيتاري_بيت_اري_ينفيرت` | `bitstring.bitarray_.BitArray.invert` | دالة |
| `بت_سترنج_بيتس_بيتس` | `bitstring.bits.Bits` | دالة |
| `بت_سترنج_بيتس_بيتس_أي` | `bitstring.bits.Bits.any` | دالة |
| `بت_سترنج_بيتس_بيتس_إلى_بايتات` | `bitstring.bits.Bits.to_bytes` | دالة |
| `بت_سترنج_بيتس_بيتس_إلى_بولس` | `bitstring.bits.Bits.to_bools` | دالة |
| `بت_سترنج_بيتس_بيتس_إلى_تيبس` | `bitstring.bits.Bits.to_tibs` | دالة |
| `بت_سترنج_بيتس_بيتس_إلى_ملف` | `bitstring.bits.Bits.to_file` | دالة |
| `بت_سترنج_بيتس_بيتس_إلى_موتابل` | `bitstring.bits.Bits.to_mutable` | دالة |
| `بت_سترنج_بيتس_بيتس_إلى_يموتابل` | `bitstring.bits.Bits.to_immutable` | دالة |
| `بت_سترنج_بيتس_بيتس_اربط` | `bitstring.bits.Bits.join` | دالة |
| `بت_سترنج_بيتس_بيتس_انسخ` | `bitstring.bits.Bits.copy` | دالة |
| `بت_سترنج_بيتس_بيتس_ب` | `bitstring.bits.Bits.pp` | دالة |
| `بت_سترنج_بيتس_بيتس_توبيتيس` | `bitstring.bits.Bits.tobytes` | دالة |
| `بت_سترنج_بيتس_بيتس_توفيل` | `bitstring.bits.Bits.tofile` | دالة |
| `بت_سترنج_بيتس_بيتس_جد` | `bitstring.bits.Bits.find` | دالة |
| `بت_سترنج_بيتس_بيتس_رفيند` | `bitstring.bits.Bits.rfind` | دالة |
| `بت_سترنج_بيتس_بيتس_ستارتسويث` | `bitstring.bits.Bits.startswith` | دالة |
| `بت_سترنج_بيتس_بيتس_عدد` | `bitstring.bits.Bits.count` | دالة |
| `بت_سترنج_بيتس_بيتس_فروم_بايتات` | `bitstring.bits.Bits.from_bytes` | دالة |
| `بت_سترنج_بيتس_بيتس_فروم_بولس` | `bitstring.bits.Bits.from_bools` | دالة |
| `بت_سترنج_بيتس_بيتس_فروم_تيبس` | `bitstring.bits.Bits.from_tibs` | دالة |
| `بت_سترنج_بيتس_بيتس_فروم_جوينيد` | `bitstring.bits.Bits.from_joined` | دالة |
| `بت_سترنج_بيتس_بيتس_فروم_دتيب` | `bitstring.bits.Bits.from_dtype` | دالة |
| `بت_سترنج_بيتس_بيتس_فروم_زيروس` | `bitstring.bits.Bits.from_zeros` | دالة |
| `بت_سترنج_بيتس_بيتس_فروم_ملف` | `bitstring.bits.Bits.from_file` | دالة |
| `بت_سترنج_بيتس_بيتس_فروم_نص` | `bitstring.bits.Bits.from_string` | دالة |
| `بت_سترنج_بيتس_بيتس_فروم_ونيس` | `bitstring.bits.Bits.from_ones` | دالة |
| `بت_سترنج_بيتس_بيتس_فرومسترينج` | `bitstring.bits.Bits.fromstring` | دالة |
| `بت_سترنج_بيتس_بيتس_فيندال` | `bitstring.bits.Bits.findall` | دالة |
| `بت_سترنج_بيتس_بيتس_قسّم` | `bitstring.bits.Bits.split` | دالة |
| `بت_سترنج_بيتس_بيتس_كل` | `bitstring.bits.Bits.all` | دالة |
| `بت_سترنج_بيتس_بيتس_كوت` | `bitstring.bits.Bits.cut` | دالة |
| `بت_سترنج_بيتس_بيتس_ونباك` | `bitstring.bits.Bits.unpack` | دالة |
| `بت_سترنج_بيتس_بيتس_يندسويث` | `bitstring.bits.Bits.endswith` | دالة |
| `بت_سترنج_بيتستور_كونست_بيت_ستور` | `bitstring.bitstore.ConstBitStore` | دالة |
| `بت_سترنج_بيتستور_كونست_بيت_ستور_إلى_تيبس` | `bitstring.bitstore.ConstBitStore.to_tibs` | دالة |
| `بت_سترنج_بيتستور_كونست_بيت_ستور_إلى_كونست` | `bitstring.bitstore.ConstBitStore.to_const` | دالة |
| `بت_سترنج_بيتستور_كونست_بيت_ستور_اربط` | `bitstring.bitstore.ConstBitStore.join` | دالة |
| `بت_سترنج_بيتستور_كونست_بيت_ستور_انسخ` | `bitstring.bitstore.ConstBitStore.copy` | دالة |
| `بت_سترنج_بيتستور_كونست_بيت_ستور_تشونكس` | `bitstring.bitstore.ConstBitStore.chunks` | دالة |
| `بت_سترنج_بيتستور_كونست_بيت_ستور_فروم_بايتات` | `bitstring.bitstore.ConstBitStore.from_bytes` | دالة |
| `بت_سترنج_بيتستور_كونست_بيت_ستور_فروم_بولس` | `bitstring.bitstore.ConstBitStore.from_bools` | دالة |
| `بت_سترنج_بيتستور_كونست_بيت_ستور_فروم_بين` | `bitstring.bitstore.ConstBitStore.from_bin` | دالة |
| `بت_سترنج_بيتستور_كونست_بيت_ستور_فروم_تيبس` | `bitstring.bitstore.ConstBitStore.from_tibs` | دالة |
| `بت_سترنج_بيتستور_كونست_بيت_ستور_فروم_زيروس` | `bitstring.bitstore.ConstBitStore.from_zeros` | دالة |
| `بت_سترنج_بيتستور_كونست_بيت_ستور_فروم_قيم` | `bitstring.bitstore.ConstBitStore.from_values` | دالة |
| `بت_سترنج_بيتستور_كونست_بيت_ستور_فروم_قيمة` | `bitstring.bitstore.ConstBitStore.from_value` | دالة |
| `بت_سترنج_بيتستور_كونست_بيت_ستور_فروم_ونيس` | `bitstring.bitstore.ConstBitStore.from_ones` | دالة |
| `بت_سترنج_بيتستور_كونست_بيت_ستور_فيندال` | `bitstring.bitstore.ConstBitStore.findall` | دالة |
| `بت_سترنج_بيتستور_كونست_بيت_ستور_فيندال_قائمة` | `bitstring.bitstore.ConstBitStore.findall_list` | دالة |
| `بت_سترنج_بيتستور_كونست_بيت_ستور_قسّم_عند` | `bitstring.bitstore.ConstBitStore.split_on` | دالة |
| `بت_سترنج_بيتستور_موتابل_بيت_ستور` | `bitstring.bitstore.MutableBitStore` | دالة |
| `بت_سترنج_بيتستور_موتابل_بيت_ستور_إلى_تيبس` | `bitstring.bitstore.MutableBitStore.to_tibs` | دالة |
| `بت_سترنج_بيتستور_موتابل_بيت_ستور_إلى_كونست` | `bitstring.bitstore.MutableBitStore.to_const` | دالة |
| `بت_سترنج_بيتستور_موتابل_بيت_ستور_اربط` | `bitstring.bitstore.MutableBitStore.join` | دالة |
| `بت_سترنج_بيتستور_موتابل_بيت_ستور_اربط_تشونكس` | `bitstring.bitstore.MutableBitStore.join_chunks` | دالة |
| `بت_سترنج_بيتستور_موتابل_بيت_ستور_اعكس` | `bitstring.bitstore.MutableBitStore.reverse` | دالة |
| `بت_سترنج_بيتستور_موتابل_بيت_ستور_اعكس_تشونكس` | `bitstring.bitstore.MutableBitStore.reverse_chunks` | دالة |
| `بت_سترنج_بيتستور_موتابل_بيت_ستور_امسح` | `bitstring.bitstore.MutableBitStore.clear` | دالة |
| `بت_سترنج_بيتستور_موتابل_بيت_ستور_انسخ` | `bitstring.bitstore.MutableBitStore.copy` | دالة |
| `بت_سترنج_بيتستور_موتابل_بيت_ستور_بيت_سواب` | `bitstring.bitstore.MutableBitStore.byte_swap` | دالة |
| `بت_سترنج_بيتستور_موتابل_بيت_ستور_دوّر_يسار` | `bitstring.bitstore.MutableBitStore.rotate_left` | دالة |
| `بت_سترنج_بيتستور_موتابل_بيت_ستور_دوّر_يمين` | `bitstring.bitstore.MutableBitStore.rotate_right` | دالة |
| `بت_سترنج_بيتستور_موتابل_بيت_ستور_ريبلاك` | `bitstring.bitstore.MutableBitStore.replace` | دالة |
| `بت_سترنج_بيتستور_موتابل_بيت_ستور_ضبط` | `bitstring.bitstore.MutableBitStore.set` | دالة |
| `بت_سترنج_بيتستور_موتابل_بيت_ستور_فروم_بايتات` | `bitstring.bitstore.MutableBitStore.from_bytes` | دالة |
| `بت_سترنج_بيتستور_موتابل_بيت_ستور_فروم_بولس` | `bitstring.bitstore.MutableBitStore.from_bools` | دالة |
| `بت_سترنج_بيتستور_موتابل_بيت_ستور_فروم_تيبس` | `bitstring.bitstore.MutableBitStore.from_tibs` | دالة |
| `بت_سترنج_بيتستور_موتابل_بيت_ستور_فروم_زيروس` | `bitstring.bitstore.MutableBitStore.from_zeros` | دالة |
| `بت_سترنج_بيتستور_موتابل_بيت_ستور_فروم_قيم` | `bitstring.bitstore.MutableBitStore.from_values` | دالة |
| `بت_سترنج_بيتستور_موتابل_بيت_ستور_فروم_ونيس` | `bitstring.bitstore.MutableBitStore.from_ones` | دالة |
| `بت_سترنج_بيتستور_موتابل_بيت_ستور_فيندال` | `bitstring.bitstore.MutableBitStore.findall` | دالة |
| `بت_سترنج_بيتستور_موتابل_بيت_ستور_فيندال_قائمة` | `bitstring.bitstore.MutableBitStore.findall_list` | دالة |
| `بت_سترنج_بيتستور_موتابل_بيت_ستور_مدّد_يسار` | `bitstring.bitstore.MutableBitStore.extend_left` | دالة |
| `بت_سترنج_بيتستور_موتابل_بيت_ستور_ينفيرت` | `bitstring.bitstore.MutableBitStore.invert` | دالة |
| `بت_سترنج_بيتستور_هيلبيرس_ب_3_بيناري_2_بيتستور` | `bitstring.bitstore_helpers.p3binary2bitstore` | دالة |
| `بت_سترنج_بيتستور_هيلبيرس_ب_4_بيناري_2_بيتستور` | `bitstring.bitstore_helpers.p4binary2bitstore` | دالة |
| `بت_سترنج_بيتستور_هيلبيرس_بفلوت_2_بيتستور` | `bitstring.bitstore_helpers.bfloat2bitstore` | دالة |
| `بت_سترنج_بيتستور_هيلبيرس_بيتستور_فروم_توكين` | `bitstring.bitstore_helpers.bitstore_from_token` | دالة |
| `بت_سترنج_بيتستور_هيلبيرس_بين_2_بيتستور` | `bitstring.bitstore_helpers.bin2bitstore` | دالة |
| `بت_سترنج_بيتستور_هيلبيرس_سي_2_بيتستور` | `bitstring.bitstore_helpers.se2bitstore` | دالة |
| `بت_سترنج_بيتستور_هيلبيرس_سي_2_بيتستور_2` | `bitstring.bitstore_helpers.sie2bitstore` | دالة |
| `بت_سترنج_بيتستور_هيلبيرس_صحيح_2_بيتستور` | `bitstring.bitstore_helpers.int2bitstore` | دالة |
| `بت_سترنج_بيتستور_هيلبيرس_عشري_2_بيتستور` | `bitstring.bitstore_helpers.float2bitstore` | دالة |
| `بت_سترنج_بيتستور_هيلبيرس_مكسينت_2_بيتستور` | `bitstring.bitstore_helpers.mxint2bitstore` | دالة |
| `بت_سترنج_بيتستور_هيلبيرس_هيكس_2_بيتستور` | `bitstring.bitstore_helpers.hex2bitstore` | دالة |
| `بت_سترنج_بيتستور_هيلبيرس_وكت_2_بيتستور` | `bitstring.bitstore_helpers.oct2bitstore` | دالة |
| `بت_سترنج_بيتستور_هيلبيرس_وي_2_بيتستور` | `bitstring.bitstore_helpers.ue2bitstore` | دالة |
| `بت_سترنج_بيتستور_هيلبيرس_وي_2_بيتستور_2` | `bitstring.bitstore_helpers.uie2bitstore` | دالة |
| `بت_سترنج_بيتستور_هيلبيرس_ي_2_م_1_مكسفب_2_بيتستور` | `bitstring.bitstore_helpers.e2m1mxfp2bitstore` | دالة |
| `بت_سترنج_بيتستور_هيلبيرس_ي_2_م_3_مكسفب_2_بيتستور` | `bitstring.bitstore_helpers.e2m3mxfp2bitstore` | دالة |
| `بت_سترنج_بيتستور_هيلبيرس_ي_3_م_2_مكسفب_2_بيتستور` | `bitstring.bitstore_helpers.e3m2mxfp2bitstore` | دالة |
| `بت_سترنج_بيتستور_هيلبيرس_ي_4_م_3_مكسفب_ساتورات_2_بيتستور` | `bitstring.bitstore_helpers.e4m3mxfp_saturate2bitstore` | دالة |
| `بت_سترنج_بيتستور_هيلبيرس_ي_4_م_3_مكسفب_وفيرفلو_2_بيتستور` | `bitstring.bitstore_helpers.e4m3mxfp_overflow2bitstore` | دالة |
| `بت_سترنج_بيتستور_هيلبيرس_ي_5_م_2_مكسفب_ساتورات_2_بيتستور` | `bitstring.bitstore_helpers.e5m2mxfp_saturate2bitstore` | دالة |
| `بت_سترنج_بيتستور_هيلبيرس_ي_5_م_2_مكسفب_وفيرفلو_2_بيتستور` | `bitstring.bitstore_helpers.e5m2mxfp_overflow2bitstore` | دالة |
| `بت_سترنج_بيتستور_هيلبيرس_ي_8_م_0_مكسفب_2_بيتستور` | `bitstring.bitstore_helpers.e8m0mxfp2bitstore` | دالة |
| `بت_سترنج_بيتستور_هيلبيرس_ينتل_2_بيتستور` | `bitstring.bitstore_helpers.intle2bitstore` | دالة |
| `بت_سترنج_دتيبيس_الويد_لينجثس` | `bitstring.dtypes.AllowedLengths` | دالة |
| `بت_سترنج_دتيبيس_الويد_لينجثس_فقط_واحد_قيمة` | `bitstring.dtypes.AllowedLengths.only_one_value` | دالة |
| `بت_سترنج_دتيبيس_دتيب` | `bitstring.dtypes.Dtype` | دالة |
| `بت_سترنج_دتيبيس_دتيب_باك` | `bitstring.dtypes.Dtype.pack` | دالة |
| `بت_سترنج_دتيبيس_دتيب_ديفينيتيون` | `bitstring.dtypes.DtypeDefinition` | دالة |
| `بت_سترنج_دتيبيس_دتيب_ديفينيتيون_جلب_دتيب` | `bitstring.dtypes.DtypeDefinition.get_dtype` | دالة |
| `بت_سترنج_دتيبيس_دتيب_ونباك` | `bitstring.dtypes.Dtype.unpack` | دالة |
| `بت_سترنج_دتيبيس_ريجيستير` | `bitstring.dtypes.Register` | دالة |
| `بت_سترنج_دتيبيس_ريجيستير_أضف_دتيب` | `bitstring.dtypes.Register.add_dtype` | دالة |
| `بت_سترنج_دتيبيس_ريجيستير_أضف_دتيب_الياس` | `bitstring.dtypes.Register.add_dtype_alias` | دالة |
| `بت_سترنج_دتيبيس_ريجيستير_جلب_دتيب` | `bitstring.dtypes.Register.get_dtype` | دالة |
| `بت_سترنج_ريدير_ريدير` | `bitstring.reader.Reader` | دالة |
| `بت_سترنج_ريدير_ريدير_ابحث_إلى` | `bitstring.reader.Reader.seek_to` | دالة |
| `بت_سترنج_ريدير_ريدير_ابحث_باست` | `bitstring.reader.Reader.seek_past` | دالة |
| `بت_سترنج_ريدير_ريدير_ابحث_باك_إلى` | `bitstring.reader.Reader.seek_back_to` | دالة |
| `بت_سترنج_ريدير_ريدير_اطّلع_بيتس` | `bitstring.reader.Reader.peek_bits` | دالة |
| `بت_سترنج_ريدير_ريدير_اطّلع_قيمة` | `bitstring.reader.Reader.peek_value` | دالة |
| `بت_سترنج_ريدير_ريدير_اقرأ_إلى` | `bitstring.reader.Reader.read_to` | دالة |
| `بت_سترنج_ريدير_ريدير_اقرأ_اري` | `bitstring.reader.Reader.read_array` | دالة |
| `بت_سترنج_ريدير_ريدير_اقرأ_باست` | `bitstring.reader.Reader.read_past` | دالة |
| `بت_سترنج_ريدير_ريدير_اقرأ_بيتس` | `bitstring.reader.Reader.read_bits` | دالة |
| `بت_سترنج_ريدير_ريدير_اقرأ_قائمة` | `bitstring.reader.Reader.read_list` | دالة |
| `بت_سترنج_ريدير_ريدير_اقرأ_قيمة` | `bitstring.reader.Reader.read_value` | دالة |
| `بت_سترنج_ريدير_ريدير_اليجن` | `bitstring.reader.Reader.align` | دالة |
| `بت_سترنج_ريدير_ريدير_بوكمارك` | `bitstring.reader.Reader.bookmark` | دالة |
| `بت_سترنج_ريدير_ريدير_فروم_ملف` | `bitstring.reader.Reader.from_file` | دالة |
| `بت_سترنج_كولاور_شاولد_وس_كولور` | `bitstring.colour.should_use_color` | دالة |
| `بت_سترنج_كولاور_كولاور` | `bitstring.colour.Colour` | دالة |
| `بت_سترنج_ميثودس_باك` | `bitstring.methods.pack` | دالة |
| `بت_سترنج_هيلبيرس_تيدي_ينبوت_نص` | `bitstring.helpers.tidy_input_string` | دالة |
| `بت_سترنج_هيلبيرس_فاليداتيد_عدد` | `bitstring.helpers.validated_count` | دالة |
| `بت_سترنج_وتيلس_ستروكتبارسير` | `bitstring.utils.structparser` | دالة |
| `بت_سترنج_وتيلس_يكسباند_براكيتس` | `bitstring.utils.expand_brackets` | دالة |
| `بت_سترنج_يكسيبتيونس_اقرأ_خطأ` | `bitstring.exceptions.ReadError` | دالة |
| `بت_سترنج_اري_MAX_ITEMS` | `bitstring.array_.MAX_ITEMS` | ثابت |
| `بت_سترنج_بيتس_MAX_CHARS` | `bitstring.bits.MAX_CHARS` | ثابت |
| `بت_سترنج_بيتستور_هيلبيرس_CACHE_SIZE` | `bitstring.bitstore_helpers.CACHE_SIZE` | ثابت |
| `بت_سترنج_دتيبيس_CACHE_SIZE` | `bitstring.dtypes.CACHE_SIZE` | ثابت |
| `بت_سترنج_دتيبيس_TOKEN_CACHE_SIZE` | `bitstring.dtypes.TOKEN_CACHE_SIZE` | ثابت |
| `بت_سترنج_وتيلس_CACHE_SIZE` | `bitstring.utils.CACHE_SIZE` | ثابت |
| `بت_سترنج_وتيلس_ناتيف_ينديان_ستروكت_ERROR` | `bitstring.utils.NATIVE_ENDIAN_STRUCT_ERROR` | ثابت |
