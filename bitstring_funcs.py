"""مولّد تلقائياً — مكتبة bitstring لـ APL.

سلاسل البت.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bitstring، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BITSTRING_FUNCS = {
    "بت_سترنج_اري_اري": "bitstring.array_.Array",
    "بت_سترنج_اري_اري_أدرج": "bitstring.array_.Array.insert",
    "بت_سترنج_اري_اري_ألحق": "bitstring.array_.Array.append",
    "بت_سترنج_اري_اري_إلى_بايتات": "bitstring.array_.Array.to_bytes",
    "بت_سترنج_اري_اري_إلى_قائمة": "bitstring.array_.Array.to_list",
    "بت_سترنج_اري_اري_إلى_ملف": "bitstring.array_.Array.to_file",
    "بت_سترنج_اري_اري_استيب": "bitstring.array_.Array.astype",
    "بت_سترنج_اري_اري_اسحب": "bitstring.array_.Array.pop",
    "بت_سترنج_اري_اري_اعكس": "bitstring.array_.Array.reverse",
    "بت_سترنج_اري_اري_ب": "bitstring.array_.Array.pp",
    "بت_سترنج_اري_اري_بيتيسواب": "bitstring.array_.Array.byteswap",
    "بت_سترنج_اري_اري_توبيتيس": "bitstring.array_.Array.tobytes",
    "بت_سترنج_اري_اري_توفيل": "bitstring.array_.Array.tofile",
    "بت_سترنج_اري_اري_توليست": "bitstring.array_.Array.tolist",
    "بت_سترنج_اري_اري_عدد": "bitstring.array_.Array.count",
    "بت_سترنج_اري_اري_فروم_بايتات": "bitstring.array_.Array.from_bytes",
    "بت_سترنج_اري_اري_فروم_زيروس": "bitstring.array_.Array.from_zeros",
    "بت_سترنج_اري_اري_فروم_ملف": "bitstring.array_.Array.from_file",
    "بت_سترنج_اري_اري_مدّد": "bitstring.array_.Array.extend",
    "بت_سترنج_اري_اري_يكوالس": "bitstring.array_.Array.equals",
    "بت_سترنج_بيتاري_بيت_اري": "bitstring.bitarray_.BitArray",
    "بت_سترنج_بيتاري_بيت_اري_أدرج": "bitstring.bitarray_.BitArray.insert",
    "بت_سترنج_بيتاري_بيت_اري_ألحق": "bitstring.bitarray_.BitArray.append",
    "بت_سترنج_بيتاري_بيت_اري_إلى_تيبس": "bitstring.bitarray_.BitArray.to_tibs",
    "بت_سترنج_بيتاري_بيت_اري_إلى_يموتابل": "bitstring.bitarray_.BitArray.to_immutable",
    "بت_سترنج_بيتاري_بيت_اري_اعكس": "bitstring.bitarray_.BitArray.reverse",
    "بت_سترنج_بيتاري_بيت_اري_امسح": "bitstring.bitarray_.BitArray.clear",
    "بت_سترنج_بيتاري_بيت_اري_انسخ": "bitstring.bitarray_.BitArray.copy",
    "بت_سترنج_بيتاري_بيت_اري_بريبيند": "bitstring.bitarray_.BitArray.prepend",
    "بت_سترنج_بيتاري_بيت_اري_بيتيسواب": "bitstring.bitarray_.BitArray.byteswap",
    "بت_سترنج_بيتاري_بيت_اري_رور": "bitstring.bitarray_.BitArray.ror",
    "بت_سترنج_بيتاري_بيت_اري_رول": "bitstring.bitarray_.BitArray.rol",
    "بت_سترنج_بيتاري_بيت_اري_ريبلاك": "bitstring.bitarray_.BitArray.replace",
    "بت_سترنج_بيتاري_بيت_اري_ضبط": "bitstring.bitarray_.BitArray.set",
    "بت_سترنج_بيتاري_بيت_اري_فروم_بايتات": "bitstring.bitarray_.BitArray.from_bytes",
    "بت_سترنج_بيتاري_بيت_اري_فروم_بولس": "bitstring.bitarray_.BitArray.from_bools",
    "بت_سترنج_بيتاري_بيت_اري_فروم_تيبس": "bitstring.bitarray_.BitArray.from_tibs",
    "بت_سترنج_بيتاري_بيت_اري_فروم_جوينيد": "bitstring.bitarray_.BitArray.from_joined",
    "بت_سترنج_بيتاري_بيت_اري_فروم_دتيب": "bitstring.bitarray_.BitArray.from_dtype",
    "بت_سترنج_بيتاري_بيت_اري_فروم_زيروس": "bitstring.bitarray_.BitArray.from_zeros",
    "بت_سترنج_بيتاري_بيت_اري_فروم_ملف": "bitstring.bitarray_.BitArray.from_file",
    "بت_سترنج_بيتاري_بيت_اري_فروم_نص": "bitstring.bitarray_.BitArray.from_string",
    "بت_سترنج_بيتاري_بيت_اري_فروم_ونيس": "bitstring.bitarray_.BitArray.from_ones",
    "بت_سترنج_بيتاري_بيت_اري_وفيروريت": "bitstring.bitarray_.BitArray.overwrite",
    "بت_سترنج_بيتاري_بيت_اري_ينفيرت": "bitstring.bitarray_.BitArray.invert",
    "بت_سترنج_بيتس_بيتس": "bitstring.bits.Bits",
    "بت_سترنج_بيتس_بيتس_أي": "bitstring.bits.Bits.any",
    "بت_سترنج_بيتس_بيتس_إلى_بايتات": "bitstring.bits.Bits.to_bytes",
    "بت_سترنج_بيتس_بيتس_إلى_بولس": "bitstring.bits.Bits.to_bools",
    "بت_سترنج_بيتس_بيتس_إلى_تيبس": "bitstring.bits.Bits.to_tibs",
    "بت_سترنج_بيتس_بيتس_إلى_ملف": "bitstring.bits.Bits.to_file",
    "بت_سترنج_بيتس_بيتس_إلى_موتابل": "bitstring.bits.Bits.to_mutable",
    "بت_سترنج_بيتس_بيتس_إلى_يموتابل": "bitstring.bits.Bits.to_immutable",
    "بت_سترنج_بيتس_بيتس_اربط": "bitstring.bits.Bits.join",
    "بت_سترنج_بيتس_بيتس_انسخ": "bitstring.bits.Bits.copy",
    "بت_سترنج_بيتس_بيتس_ب": "bitstring.bits.Bits.pp",
    "بت_سترنج_بيتس_بيتس_توبيتيس": "bitstring.bits.Bits.tobytes",
    "بت_سترنج_بيتس_بيتس_توفيل": "bitstring.bits.Bits.tofile",
    "بت_سترنج_بيتس_بيتس_جد": "bitstring.bits.Bits.find",
    "بت_سترنج_بيتس_بيتس_رفيند": "bitstring.bits.Bits.rfind",
    "بت_سترنج_بيتس_بيتس_ستارتسويث": "bitstring.bits.Bits.startswith",
    "بت_سترنج_بيتس_بيتس_عدد": "bitstring.bits.Bits.count",
    "بت_سترنج_بيتس_بيتس_فروم_بايتات": "bitstring.bits.Bits.from_bytes",
    "بت_سترنج_بيتس_بيتس_فروم_بولس": "bitstring.bits.Bits.from_bools",
    "بت_سترنج_بيتس_بيتس_فروم_تيبس": "bitstring.bits.Bits.from_tibs",
    "بت_سترنج_بيتس_بيتس_فروم_جوينيد": "bitstring.bits.Bits.from_joined",
    "بت_سترنج_بيتس_بيتس_فروم_دتيب": "bitstring.bits.Bits.from_dtype",
    "بت_سترنج_بيتس_بيتس_فروم_زيروس": "bitstring.bits.Bits.from_zeros",
    "بت_سترنج_بيتس_بيتس_فروم_ملف": "bitstring.bits.Bits.from_file",
    "بت_سترنج_بيتس_بيتس_فروم_نص": "bitstring.bits.Bits.from_string",
    "بت_سترنج_بيتس_بيتس_فروم_ونيس": "bitstring.bits.Bits.from_ones",
    "بت_سترنج_بيتس_بيتس_فرومسترينج": "bitstring.bits.Bits.fromstring",
    "بت_سترنج_بيتس_بيتس_فيندال": "bitstring.bits.Bits.findall",
    "بت_سترنج_بيتس_بيتس_قسّم": "bitstring.bits.Bits.split",
    "بت_سترنج_بيتس_بيتس_كل": "bitstring.bits.Bits.all",
    "بت_سترنج_بيتس_بيتس_كوت": "bitstring.bits.Bits.cut",
    "بت_سترنج_بيتس_بيتس_ونباك": "bitstring.bits.Bits.unpack",
    "بت_سترنج_بيتس_بيتس_يندسويث": "bitstring.bits.Bits.endswith",
    "بت_سترنج_بيتستور_كونست_بيت_ستور": "bitstring.bitstore.ConstBitStore",
    "بت_سترنج_بيتستور_كونست_بيت_ستور_إلى_تيبس": "bitstring.bitstore.ConstBitStore.to_tibs",
    "بت_سترنج_بيتستور_كونست_بيت_ستور_إلى_كونست": "bitstring.bitstore.ConstBitStore.to_const",
    "بت_سترنج_بيتستور_كونست_بيت_ستور_اربط": "bitstring.bitstore.ConstBitStore.join",
    "بت_سترنج_بيتستور_كونست_بيت_ستور_انسخ": "bitstring.bitstore.ConstBitStore.copy",
    "بت_سترنج_بيتستور_كونست_بيت_ستور_تشونكس": "bitstring.bitstore.ConstBitStore.chunks",
    "بت_سترنج_بيتستور_كونست_بيت_ستور_فروم_بايتات": "bitstring.bitstore.ConstBitStore.from_bytes",
    "بت_سترنج_بيتستور_كونست_بيت_ستور_فروم_بولس": "bitstring.bitstore.ConstBitStore.from_bools",
    "بت_سترنج_بيتستور_كونست_بيت_ستور_فروم_بين": "bitstring.bitstore.ConstBitStore.from_bin",
    "بت_سترنج_بيتستور_كونست_بيت_ستور_فروم_تيبس": "bitstring.bitstore.ConstBitStore.from_tibs",
    "بت_سترنج_بيتستور_كونست_بيت_ستور_فروم_زيروس": "bitstring.bitstore.ConstBitStore.from_zeros",
    "بت_سترنج_بيتستور_كونست_بيت_ستور_فروم_قيم": "bitstring.bitstore.ConstBitStore.from_values",
    "بت_سترنج_بيتستور_كونست_بيت_ستور_فروم_قيمة": "bitstring.bitstore.ConstBitStore.from_value",
    "بت_سترنج_بيتستور_كونست_بيت_ستور_فروم_ونيس": "bitstring.bitstore.ConstBitStore.from_ones",
    "بت_سترنج_بيتستور_كونست_بيت_ستور_فيندال": "bitstring.bitstore.ConstBitStore.findall",
    "بت_سترنج_بيتستور_كونست_بيت_ستور_فيندال_قائمة": "bitstring.bitstore.ConstBitStore.findall_list",
    "بت_سترنج_بيتستور_كونست_بيت_ستور_قسّم_عند": "bitstring.bitstore.ConstBitStore.split_on",
    "بت_سترنج_بيتستور_موتابل_بيت_ستور": "bitstring.bitstore.MutableBitStore",
    "بت_سترنج_بيتستور_موتابل_بيت_ستور_إلى_تيبس": "bitstring.bitstore.MutableBitStore.to_tibs",
    "بت_سترنج_بيتستور_موتابل_بيت_ستور_إلى_كونست": "bitstring.bitstore.MutableBitStore.to_const",
    "بت_سترنج_بيتستور_موتابل_بيت_ستور_اربط": "bitstring.bitstore.MutableBitStore.join",
    "بت_سترنج_بيتستور_موتابل_بيت_ستور_اربط_تشونكس": "bitstring.bitstore.MutableBitStore.join_chunks",
    "بت_سترنج_بيتستور_موتابل_بيت_ستور_اعكس": "bitstring.bitstore.MutableBitStore.reverse",
    "بت_سترنج_بيتستور_موتابل_بيت_ستور_اعكس_تشونكس": "bitstring.bitstore.MutableBitStore.reverse_chunks",
    "بت_سترنج_بيتستور_موتابل_بيت_ستور_امسح": "bitstring.bitstore.MutableBitStore.clear",
    "بت_سترنج_بيتستور_موتابل_بيت_ستور_انسخ": "bitstring.bitstore.MutableBitStore.copy",
    "بت_سترنج_بيتستور_موتابل_بيت_ستور_بيت_سواب": "bitstring.bitstore.MutableBitStore.byte_swap",
    "بت_سترنج_بيتستور_موتابل_بيت_ستور_دوّر_يسار": "bitstring.bitstore.MutableBitStore.rotate_left",
    "بت_سترنج_بيتستور_موتابل_بيت_ستور_دوّر_يمين": "bitstring.bitstore.MutableBitStore.rotate_right",
    "بت_سترنج_بيتستور_موتابل_بيت_ستور_ريبلاك": "bitstring.bitstore.MutableBitStore.replace",
    "بت_سترنج_بيتستور_موتابل_بيت_ستور_ضبط": "bitstring.bitstore.MutableBitStore.set",
    "بت_سترنج_بيتستور_موتابل_بيت_ستور_فروم_بايتات": "bitstring.bitstore.MutableBitStore.from_bytes",
    "بت_سترنج_بيتستور_موتابل_بيت_ستور_فروم_بولس": "bitstring.bitstore.MutableBitStore.from_bools",
    "بت_سترنج_بيتستور_موتابل_بيت_ستور_فروم_تيبس": "bitstring.bitstore.MutableBitStore.from_tibs",
    "بت_سترنج_بيتستور_موتابل_بيت_ستور_فروم_زيروس": "bitstring.bitstore.MutableBitStore.from_zeros",
    "بت_سترنج_بيتستور_موتابل_بيت_ستور_فروم_قيم": "bitstring.bitstore.MutableBitStore.from_values",
    "بت_سترنج_بيتستور_موتابل_بيت_ستور_فروم_ونيس": "bitstring.bitstore.MutableBitStore.from_ones",
    "بت_سترنج_بيتستور_موتابل_بيت_ستور_فيندال": "bitstring.bitstore.MutableBitStore.findall",
    "بت_سترنج_بيتستور_موتابل_بيت_ستور_فيندال_قائمة": "bitstring.bitstore.MutableBitStore.findall_list",
    "بت_سترنج_بيتستور_موتابل_بيت_ستور_مدّد_يسار": "bitstring.bitstore.MutableBitStore.extend_left",
    "بت_سترنج_بيتستور_موتابل_بيت_ستور_ينفيرت": "bitstring.bitstore.MutableBitStore.invert",
    "بت_سترنج_بيتستور_هيلبيرس_ب_3_بيناري_2_بيتستور": "bitstring.bitstore_helpers.p3binary2bitstore",
    "بت_سترنج_بيتستور_هيلبيرس_ب_4_بيناري_2_بيتستور": "bitstring.bitstore_helpers.p4binary2bitstore",
    "بت_سترنج_بيتستور_هيلبيرس_بفلوت_2_بيتستور": "bitstring.bitstore_helpers.bfloat2bitstore",
    "بت_سترنج_بيتستور_هيلبيرس_بيتستور_فروم_توكين": "bitstring.bitstore_helpers.bitstore_from_token",
    "بت_سترنج_بيتستور_هيلبيرس_بين_2_بيتستور": "bitstring.bitstore_helpers.bin2bitstore",
    "بت_سترنج_بيتستور_هيلبيرس_سي_2_بيتستور": "bitstring.bitstore_helpers.se2bitstore",
    "بت_سترنج_بيتستور_هيلبيرس_سي_2_بيتستور_2": "bitstring.bitstore_helpers.sie2bitstore",
    "بت_سترنج_بيتستور_هيلبيرس_صحيح_2_بيتستور": "bitstring.bitstore_helpers.int2bitstore",
    "بت_سترنج_بيتستور_هيلبيرس_عشري_2_بيتستور": "bitstring.bitstore_helpers.float2bitstore",
    "بت_سترنج_بيتستور_هيلبيرس_مكسينت_2_بيتستور": "bitstring.bitstore_helpers.mxint2bitstore",
    "بت_سترنج_بيتستور_هيلبيرس_هيكس_2_بيتستور": "bitstring.bitstore_helpers.hex2bitstore",
    "بت_سترنج_بيتستور_هيلبيرس_وكت_2_بيتستور": "bitstring.bitstore_helpers.oct2bitstore",
    "بت_سترنج_بيتستور_هيلبيرس_وي_2_بيتستور": "bitstring.bitstore_helpers.ue2bitstore",
    "بت_سترنج_بيتستور_هيلبيرس_وي_2_بيتستور_2": "bitstring.bitstore_helpers.uie2bitstore",
    "بت_سترنج_بيتستور_هيلبيرس_ي_2_م_1_مكسفب_2_بيتستور": "bitstring.bitstore_helpers.e2m1mxfp2bitstore",
    "بت_سترنج_بيتستور_هيلبيرس_ي_2_م_3_مكسفب_2_بيتستور": "bitstring.bitstore_helpers.e2m3mxfp2bitstore",
    "بت_سترنج_بيتستور_هيلبيرس_ي_3_م_2_مكسفب_2_بيتستور": "bitstring.bitstore_helpers.e3m2mxfp2bitstore",
    "بت_سترنج_بيتستور_هيلبيرس_ي_4_م_3_مكسفب_ساتورات_2_بيتستور": "bitstring.bitstore_helpers.e4m3mxfp_saturate2bitstore",
    "بت_سترنج_بيتستور_هيلبيرس_ي_4_م_3_مكسفب_وفيرفلو_2_بيتستور": "bitstring.bitstore_helpers.e4m3mxfp_overflow2bitstore",
    "بت_سترنج_بيتستور_هيلبيرس_ي_5_م_2_مكسفب_ساتورات_2_بيتستور": "bitstring.bitstore_helpers.e5m2mxfp_saturate2bitstore",
    "بت_سترنج_بيتستور_هيلبيرس_ي_5_م_2_مكسفب_وفيرفلو_2_بيتستور": "bitstring.bitstore_helpers.e5m2mxfp_overflow2bitstore",
    "بت_سترنج_بيتستور_هيلبيرس_ي_8_م_0_مكسفب_2_بيتستور": "bitstring.bitstore_helpers.e8m0mxfp2bitstore",
    "بت_سترنج_بيتستور_هيلبيرس_ينتل_2_بيتستور": "bitstring.bitstore_helpers.intle2bitstore",
    "بت_سترنج_دتيبيس_الويد_لينجثس": "bitstring.dtypes.AllowedLengths",
    "بت_سترنج_دتيبيس_الويد_لينجثس_فقط_واحد_قيمة": "bitstring.dtypes.AllowedLengths.only_one_value",
    "بت_سترنج_دتيبيس_دتيب": "bitstring.dtypes.Dtype",
    "بت_سترنج_دتيبيس_دتيب_باك": "bitstring.dtypes.Dtype.pack",
    "بت_سترنج_دتيبيس_دتيب_ديفينيتيون": "bitstring.dtypes.DtypeDefinition",
    "بت_سترنج_دتيبيس_دتيب_ديفينيتيون_جلب_دتيب": "bitstring.dtypes.DtypeDefinition.get_dtype",
    "بت_سترنج_دتيبيس_دتيب_ونباك": "bitstring.dtypes.Dtype.unpack",
    "بت_سترنج_دتيبيس_ريجيستير": "bitstring.dtypes.Register",
    "بت_سترنج_دتيبيس_ريجيستير_أضف_دتيب": "bitstring.dtypes.Register.add_dtype",
    "بت_سترنج_دتيبيس_ريجيستير_أضف_دتيب_الياس": "bitstring.dtypes.Register.add_dtype_alias",
    "بت_سترنج_دتيبيس_ريجيستير_جلب_دتيب": "bitstring.dtypes.Register.get_dtype",
    "بت_سترنج_ريدير_ريدير": "bitstring.reader.Reader",
    "بت_سترنج_ريدير_ريدير_ابحث_إلى": "bitstring.reader.Reader.seek_to",
    "بت_سترنج_ريدير_ريدير_ابحث_باست": "bitstring.reader.Reader.seek_past",
    "بت_سترنج_ريدير_ريدير_ابحث_باك_إلى": "bitstring.reader.Reader.seek_back_to",
    "بت_سترنج_ريدير_ريدير_اطّلع_بيتس": "bitstring.reader.Reader.peek_bits",
    "بت_سترنج_ريدير_ريدير_اطّلع_قيمة": "bitstring.reader.Reader.peek_value",
    "بت_سترنج_ريدير_ريدير_اقرأ_إلى": "bitstring.reader.Reader.read_to",
    "بت_سترنج_ريدير_ريدير_اقرأ_اري": "bitstring.reader.Reader.read_array",
    "بت_سترنج_ريدير_ريدير_اقرأ_باست": "bitstring.reader.Reader.read_past",
    "بت_سترنج_ريدير_ريدير_اقرأ_بيتس": "bitstring.reader.Reader.read_bits",
    "بت_سترنج_ريدير_ريدير_اقرأ_قائمة": "bitstring.reader.Reader.read_list",
    "بت_سترنج_ريدير_ريدير_اقرأ_قيمة": "bitstring.reader.Reader.read_value",
    "بت_سترنج_ريدير_ريدير_اليجن": "bitstring.reader.Reader.align",
    "بت_سترنج_ريدير_ريدير_بوكمارك": "bitstring.reader.Reader.bookmark",
    "بت_سترنج_ريدير_ريدير_فروم_ملف": "bitstring.reader.Reader.from_file",
    "بت_سترنج_كولاور_شاولد_وس_كولور": "bitstring.colour.should_use_color",
    "بت_سترنج_كولاور_كولاور": "bitstring.colour.Colour",
    "بت_سترنج_ميثودس_باك": "bitstring.methods.pack",
    "بت_سترنج_هيلبيرس_تيدي_ينبوت_نص": "bitstring.helpers.tidy_input_string",
    "بت_سترنج_هيلبيرس_فاليداتيد_عدد": "bitstring.helpers.validated_count",
    "بت_سترنج_وتيلس_ستروكتبارسير": "bitstring.utils.structparser",
    "بت_سترنج_وتيلس_يكسباند_براكيتس": "bitstring.utils.expand_brackets",
    "بت_سترنج_يكسيبتيونس_اقرأ_خطأ": "bitstring.exceptions.ReadError",
}

BITSTRING_CONSTS = {
    "بت_سترنج_اري_MAX_ITEMS": "bitstring.array_.MAX_ITEMS",
    "بت_سترنج_بيتس_MAX_CHARS": "bitstring.bits.MAX_CHARS",
    "بت_سترنج_بيتستور_هيلبيرس_CACHE_SIZE": "bitstring.bitstore_helpers.CACHE_SIZE",
    "بت_سترنج_دتيبيس_CACHE_SIZE": "bitstring.dtypes.CACHE_SIZE",
    "بت_سترنج_دتيبيس_TOKEN_CACHE_SIZE": "bitstring.dtypes.TOKEN_CACHE_SIZE",
    "بت_سترنج_وتيلس_CACHE_SIZE": "bitstring.utils.CACHE_SIZE",
    "بت_سترنج_وتيلس_ناتيف_ينديان_ستروكت_ERROR": "bitstring.utils.NATIVE_ENDIAN_STRUCT_ERROR",
}

IMPORT_MODULES = ['bitstring', 'bitstring.array_', 'bitstring.bitarray_', 'bitstring.bits', 'bitstring.bitstore', 'bitstring.bitstore_helpers', 'bitstring.colour', 'bitstring.dtypes', 'bitstring.exceptions', 'bitstring.helpers', 'bitstring.methods', 'bitstring.reader', 'bitstring.utils']
IMPORT_CHECK = r"(?<![\w.])(?:bitstring)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BITSTRING_HELP = [
    "# bitstring - سلاسل البت",
]

_BITSTRING_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bitstring_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BITSTRING_CONSTS:
        return BITSTRING_CONSTS[word]
    if word in BITSTRING_FUNCS:
        return BITSTRING_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BITSTRING_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BITSTRING_TOKEN.sub(_bitstring_replace, text)
