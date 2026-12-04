"""مولّد تلقائياً — مكتبة pgvector لـ APL.

مكتبة pgvector للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pgvector، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PGVECTOR_FUNCS = {
    "بجفيكتور_اسينكبج_ريجيستير_ريجيستير_فيكتور": "pgvector.asyncpg.register.register_vector",
    "بجفيكتور_بسيكوبج_2_ريجيستير_ريجيستير_فيكتور": "pgvector.psycopg2.register.register_vector",
    "بجفيكتور_بسيكوبج_2_سبارسيفيك_ريجيستير_سبارسيفيك_معلومات": "pgvector.psycopg2.sparsevec.register_sparsevec_info",
    "بجفيكتور_بسيكوبج_2_سبارسيفيك_سبارسيفيك_ادابتير": "pgvector.psycopg2.sparsevec.SparsevecAdapter",
    "بجفيكتور_بسيكوبج_2_سبارسيفيك_سبارسيفيك_ادابتير_جيتكوتيد": "pgvector.psycopg2.sparsevec.SparsevecAdapter.getquoted",
    "بجفيكتور_بسيكوبج_2_سبارسيفيك_كاست_سبارسيفيك": "pgvector.psycopg2.sparsevec.cast_sparsevec",
    "بجفيكتور_بسيكوبج_2_فيكتور_ريجيستير_فيكتور_معلومات": "pgvector.psycopg2.vector.register_vector_info",
    "بجفيكتور_بسيكوبج_2_فيكتور_فيكتور_ادابتير": "pgvector.psycopg2.vector.VectorAdapter",
    "بجفيكتور_بسيكوبج_2_فيكتور_فيكتور_ادابتير_جيتكوتيد": "pgvector.psycopg2.vector.VectorAdapter.getquoted",
    "بجفيكتور_بسيكوبج_2_فيكتور_كاست_فيكتور": "pgvector.psycopg2.vector.cast_vector",
    "بجفيكتور_بسيكوبج_2_هالفيك_ريجيستير_هالفيك_معلومات": "pgvector.psycopg2.halfvec.register_halfvec_info",
    "بجفيكتور_بسيكوبج_2_هالفيك_كاست_هالفيك": "pgvector.psycopg2.halfvec.cast_halfvec",
    "بجفيكتور_بسيكوبج_2_هالفيك_هالفيك_ادابتير": "pgvector.psycopg2.halfvec.HalfvecAdapter",
    "بجفيكتور_بسيكوبج_2_هالفيك_هالفيك_ادابتير_جيتكوتيد": "pgvector.psycopg2.halfvec.HalfvecAdapter.getquoted",
    "بجفيكتور_بسيكوبج_بيت_بيت_بيناري_دومبير": "pgvector.psycopg.bit.BitBinaryDumper",
    "بجفيكتور_بسيكوبج_بيت_بيت_بيناري_دومبير_فرّغ": "pgvector.psycopg.bit.BitBinaryDumper.dump",
    "بجفيكتور_بسيكوبج_بيت_بيت_دومبير": "pgvector.psycopg.bit.BitDumper",
    "بجفيكتور_بسيكوبج_بيت_بيت_دومبير_فرّغ": "pgvector.psycopg.bit.BitDumper.dump",
    "بجفيكتور_بسيكوبج_بيت_ريجيستير_بيت_معلومات": "pgvector.psycopg.bit.register_bit_info",
    "بجفيكتور_بسيكوبج_ريجيستير_ريجيستير_فيكتور": "pgvector.psycopg.register.register_vector",
    "بجفيكتور_بسيكوبج_ريجيستير_ريجيستير_فيكتور_اسينك": "pgvector.psycopg.register.register_vector_async",
    "بجفيكتور_بسيكوبج_سبارسيفيك_ريجيستير_سبارسيفيك_معلومات": "pgvector.psycopg.sparsevec.register_sparsevec_info",
    "بجفيكتور_بسيكوبج_سبارسيفيك_سبارس_فيكتور_بيناري_دومبير": "pgvector.psycopg.sparsevec.SparseVectorBinaryDumper",
    "بجفيكتور_بسيكوبج_سبارسيفيك_سبارس_فيكتور_بيناري_دومبير_فرّغ": "pgvector.psycopg.sparsevec.SparseVectorBinaryDumper.dump",
    "بجفيكتور_بسيكوبج_سبارسيفيك_سبارس_فيكتور_بيناري_لودير": "pgvector.psycopg.sparsevec.SparseVectorBinaryLoader",
    "بجفيكتور_بسيكوبج_سبارسيفيك_سبارس_فيكتور_بيناري_لودير_حمّل": "pgvector.psycopg.sparsevec.SparseVectorBinaryLoader.load",
    "بجفيكتور_بسيكوبج_سبارسيفيك_سبارس_فيكتور_دومبير": "pgvector.psycopg.sparsevec.SparseVectorDumper",
    "بجفيكتور_بسيكوبج_سبارسيفيك_سبارس_فيكتور_دومبير_فرّغ": "pgvector.psycopg.sparsevec.SparseVectorDumper.dump",
    "بجفيكتور_بسيكوبج_سبارسيفيك_سبارس_فيكتور_لودير": "pgvector.psycopg.sparsevec.SparseVectorLoader",
    "بجفيكتور_بسيكوبج_سبارسيفيك_سبارس_فيكتور_لودير_حمّل": "pgvector.psycopg.sparsevec.SparseVectorLoader.load",
    "بجفيكتور_بسيكوبج_فيكتور_ريجيستير_فيكتور_معلومات": "pgvector.psycopg.vector.register_vector_info",
    "بجفيكتور_بسيكوبج_فيكتور_فيكتور_بيناري_دومبير": "pgvector.psycopg.vector.VectorBinaryDumper",
    "بجفيكتور_بسيكوبج_فيكتور_فيكتور_بيناري_دومبير_فرّغ": "pgvector.psycopg.vector.VectorBinaryDumper.dump",
    "بجفيكتور_بسيكوبج_فيكتور_فيكتور_بيناري_لودير": "pgvector.psycopg.vector.VectorBinaryLoader",
    "بجفيكتور_بسيكوبج_فيكتور_فيكتور_بيناري_لودير_حمّل": "pgvector.psycopg.vector.VectorBinaryLoader.load",
    "بجفيكتور_بسيكوبج_فيكتور_فيكتور_دومبير": "pgvector.psycopg.vector.VectorDumper",
    "بجفيكتور_بسيكوبج_فيكتور_فيكتور_دومبير_فرّغ": "pgvector.psycopg.vector.VectorDumper.dump",
    "بجفيكتور_بسيكوبج_فيكتور_فيكتور_لودير": "pgvector.psycopg.vector.VectorLoader",
    "بجفيكتور_بسيكوبج_فيكتور_فيكتور_لودير_حمّل": "pgvector.psycopg.vector.VectorLoader.load",
    "بجفيكتور_بسيكوبج_هالفيك_ريجيستير_هالفيك_معلومات": "pgvector.psycopg.halfvec.register_halfvec_info",
    "بجفيكتور_بسيكوبج_هالفيك_هالف_فيكتور_بيناري_دومبير": "pgvector.psycopg.halfvec.HalfVectorBinaryDumper",
    "بجفيكتور_بسيكوبج_هالفيك_هالف_فيكتور_بيناري_دومبير_فرّغ": "pgvector.psycopg.halfvec.HalfVectorBinaryDumper.dump",
    "بجفيكتور_بسيكوبج_هالفيك_هالف_فيكتور_بيناري_لودير": "pgvector.psycopg.halfvec.HalfVectorBinaryLoader",
    "بجفيكتور_بسيكوبج_هالفيك_هالف_فيكتور_بيناري_لودير_حمّل": "pgvector.psycopg.halfvec.HalfVectorBinaryLoader.load",
    "بجفيكتور_بسيكوبج_هالفيك_هالف_فيكتور_دومبير": "pgvector.psycopg.halfvec.HalfVectorDumper",
    "بجفيكتور_بسيكوبج_هالفيك_هالف_فيكتور_دومبير_فرّغ": "pgvector.psycopg.halfvec.HalfVectorDumper.dump",
    "بجفيكتور_بسيكوبج_هالفيك_هالف_فيكتور_لودير": "pgvector.psycopg.halfvec.HalfVectorLoader",
    "بجفيكتور_بسيكوبج_هالفيك_هالف_فيكتور_لودير_حمّل": "pgvector.psycopg.halfvec.HalfVectorLoader.load",
    "بجفيكتور_بيت_بيت": "pgvector.bit.Bit",
    "بجفيكتور_بيت_بيت_إلى_بيناري": "pgvector.bit.Bit.to_binary",
    "بجفيكتور_بيت_بيت_إلى_قائمة": "pgvector.bit.Bit.to_list",
    "بجفيكتور_بيت_بيت_إلى_نص": "pgvector.bit.Bit.to_text",
    "بجفيكتور_بيت_بيت_إلى_نومبي": "pgvector.bit.Bit.to_numpy",
    "بجفيكتور_بيت_بيت_فروم_بيناري": "pgvector.bit.Bit.from_binary",
    "بجفيكتور_بيت_بيت_فروم_نص": "pgvector.bit.Bit.from_text",
    "بجفيكتور_بيوي_بيت_ثابت_بيت_فيلد": "pgvector.peewee.bit.FixedBitField",
    "بجفيكتور_بيوي_بيت_ثابت_بيت_فيلد_جاكارد_ديستانك": "pgvector.peewee.bit.FixedBitField.jaccard_distance",
    "بجفيكتور_بيوي_بيت_ثابت_بيت_فيلد_جلب_موديفيرس": "pgvector.peewee.bit.FixedBitField.get_modifiers",
    "بجفيكتور_بيوي_بيت_ثابت_بيت_فيلد_هامينج_ديستانك": "pgvector.peewee.bit.FixedBitField.hamming_distance",
    "بجفيكتور_بيوي_سبارسيفيك_سبارس_فيكتور_فيلد": "pgvector.peewee.sparsevec.SparseVectorField",
    "بجفيكتور_بيوي_سبارسيفيك_سبارس_فيكتور_فيلد_أقصى_ينير_ضرب": "pgvector.peewee.sparsevec.SparseVectorField.max_inner_product",
    "بجفيكتور_بيوي_سبارسيفيك_سبارس_فيكتور_فيلد_بيثون_قيمة": "pgvector.peewee.sparsevec.SparseVectorField.python_value",
    "بجفيكتور_بيوي_سبارسيفيك_سبارس_فيكتور_فيلد_جلب_موديفيرس": "pgvector.peewee.sparsevec.SparseVectorField.get_modifiers",
    "بجفيكتور_بيوي_سبارسيفيك_سبارس_فيكتور_فيلد_دب_قيمة": "pgvector.peewee.sparsevec.SparseVectorField.db_value",
    "بجفيكتور_بيوي_سبارسيفيك_سبارس_فيكتور_فيلد_كوسين_ديستانك": "pgvector.peewee.sparsevec.SparseVectorField.cosine_distance",
    "بجفيكتور_بيوي_سبارسيفيك_سبارس_فيكتور_فيلد_ل_1_ديستانك": "pgvector.peewee.sparsevec.SparseVectorField.l1_distance",
    "بجفيكتور_بيوي_سبارسيفيك_سبارس_فيكتور_فيلد_ل_2_ديستانك": "pgvector.peewee.sparsevec.SparseVectorField.l2_distance",
    "بجفيكتور_بيوي_فيكتور_فيكتور_فيلد": "pgvector.peewee.vector.VectorField",
    "بجفيكتور_بيوي_فيكتور_فيكتور_فيلد_أقصى_ينير_ضرب": "pgvector.peewee.vector.VectorField.max_inner_product",
    "بجفيكتور_بيوي_فيكتور_فيكتور_فيلد_بيثون_قيمة": "pgvector.peewee.vector.VectorField.python_value",
    "بجفيكتور_بيوي_فيكتور_فيكتور_فيلد_جلب_موديفيرس": "pgvector.peewee.vector.VectorField.get_modifiers",
    "بجفيكتور_بيوي_فيكتور_فيكتور_فيلد_دب_قيمة": "pgvector.peewee.vector.VectorField.db_value",
    "بجفيكتور_بيوي_فيكتور_فيكتور_فيلد_كوسين_ديستانك": "pgvector.peewee.vector.VectorField.cosine_distance",
    "بجفيكتور_بيوي_فيكتور_فيكتور_فيلد_ل_1_ديستانك": "pgvector.peewee.vector.VectorField.l1_distance",
    "بجفيكتور_بيوي_فيكتور_فيكتور_فيلد_ل_2_ديستانك": "pgvector.peewee.vector.VectorField.l2_distance",
    "بجفيكتور_بيوي_هالفيك_هالف_فيكتور_فيلد": "pgvector.peewee.halfvec.HalfVectorField",
    "بجفيكتور_بيوي_هالفيك_هالف_فيكتور_فيلد_أقصى_ينير_ضرب": "pgvector.peewee.halfvec.HalfVectorField.max_inner_product",
    "بجفيكتور_بيوي_هالفيك_هالف_فيكتور_فيلد_بيثون_قيمة": "pgvector.peewee.halfvec.HalfVectorField.python_value",
    "بجفيكتور_بيوي_هالفيك_هالف_فيكتور_فيلد_جلب_موديفيرس": "pgvector.peewee.halfvec.HalfVectorField.get_modifiers",
    "بجفيكتور_بيوي_هالفيك_هالف_فيكتور_فيلد_دب_قيمة": "pgvector.peewee.halfvec.HalfVectorField.db_value",
    "بجفيكتور_بيوي_هالفيك_هالف_فيكتور_فيلد_كوسين_ديستانك": "pgvector.peewee.halfvec.HalfVectorField.cosine_distance",
    "بجفيكتور_بيوي_هالفيك_هالف_فيكتور_فيلد_ل_1_ديستانك": "pgvector.peewee.halfvec.HalfVectorField.l1_distance",
    "بجفيكتور_بيوي_هالفيك_هالف_فيكتور_فيلد_ل_2_ديستانك": "pgvector.peewee.halfvec.HalfVectorField.l2_distance",
    "بجفيكتور_دجانجو_بيت_بيت_فورم_فيلد": "pgvector.django.bit.BitFormField",
    "بجفيكتور_دجانجو_بيت_بيت_فورم_فيلد_إلى_بيثون": "pgvector.django.bit.BitFormField.to_python",
    "بجفيكتور_دجانجو_بيت_بيت_فيلد": "pgvector.django.bit.BitField",
    "بجفيكتور_دجانجو_بيت_بيت_فيلد_دب_نوع": "pgvector.django.bit.BitField.db_type",
    "بجفيكتور_دجانجو_بيت_بيت_فيلد_ديكونستروكت": "pgvector.django.bit.BitField.deconstruct",
    "بجفيكتور_دجانجو_بيت_بيت_فيلد_فورمفيلد": "pgvector.django.bit.BitField.formfield",
    "بجفيكتور_دجانجو_سبارسيفيك_سبارس_فيكتور_فورم_فيلد": "pgvector.django.sparsevec.SparseVectorFormField",
    "بجفيكتور_دجانجو_سبارسيفيك_سبارس_فيكتور_فورم_فيلد_إلى_بيثون": "pgvector.django.sparsevec.SparseVectorFormField.to_python",
    "بجفيكتور_دجانجو_سبارسيفيك_سبارس_فيكتور_فيلد": "pgvector.django.sparsevec.SparseVectorField",
    "بجفيكتور_دجانجو_سبارسيفيك_سبارس_فيكتور_فيلد_إلى_بيثون": "pgvector.django.sparsevec.SparseVectorField.to_python",
    "بجفيكتور_دجانجو_سبارسيفيك_سبارس_فيكتور_فيلد_جلب_بريب_قيمة": "pgvector.django.sparsevec.SparseVectorField.get_prep_value",
    "بجفيكتور_دجانجو_سبارسيفيك_سبارس_فيكتور_فيلد_دب_نوع": "pgvector.django.sparsevec.SparseVectorField.db_type",
    "بجفيكتور_دجانجو_سبارسيفيك_سبارس_فيكتور_فيلد_ديكونستروكت": "pgvector.django.sparsevec.SparseVectorField.deconstruct",
    "بجفيكتور_دجانجو_سبارسيفيك_سبارس_فيكتور_فيلد_فروم_دب_قيمة": "pgvector.django.sparsevec.SparseVectorField.from_db_value",
    "بجفيكتور_دجانجو_سبارسيفيك_سبارس_فيكتور_فيلد_فورمفيلد": "pgvector.django.sparsevec.SparseVectorField.formfield",
    "بجفيكتور_دجانجو_سبارسيفيك_سبارس_فيكتور_فيلد_قيمة_إلى_نص": "pgvector.django.sparsevec.SparseVectorField.value_to_string",
    "بجفيكتور_دجانجو_سبارسيفيك_سبارس_فيكتور_ويدجيت": "pgvector.django.sparsevec.SparseVectorWidget",
    "بجفيكتور_دجانجو_سبارسيفيك_سبارس_فيكتور_ويدجيت_فورمات_قيمة": "pgvector.django.sparsevec.SparseVectorWidget.format_value",
    "بجفيكتور_دجانجو_فونكتيونس_L_1_ديستانك": "pgvector.django.functions.L1Distance",
    "بجفيكتور_دجانجو_فونكتيونس_L_2_ديستانك": "pgvector.django.functions.L2Distance",
    "بجفيكتور_دجانجو_فونكتيونس_أقصى_ينير_ضرب": "pgvector.django.functions.MaxInnerProduct",
    "بجفيكتور_دجانجو_فونكتيونس_بيت_ديستانك_أساس": "pgvector.django.functions.BitDistanceBase",
    "بجفيكتور_دجانجو_فونكتيونس_جاكارد_ديستانك": "pgvector.django.functions.JaccardDistance",
    "بجفيكتور_دجانجو_فونكتيونس_ديستانك_أساس": "pgvector.django.functions.DistanceBase",
    "بجفيكتور_دجانجو_فونكتيونس_كوسين_ديستانك": "pgvector.django.functions.CosineDistance",
    "بجفيكتور_دجانجو_فونكتيونس_هامينج_ديستانك": "pgvector.django.functions.HammingDistance",
    "بجفيكتور_دجانجو_فيكتور_فيكتور_فورم_فيلد": "pgvector.django.vector.VectorFormField",
    "بجفيكتور_دجانجو_فيكتور_فيكتور_فورم_فيلد_إلى_بيثون": "pgvector.django.vector.VectorFormField.to_python",
    "بجفيكتور_دجانجو_فيكتور_فيكتور_فيلد": "pgvector.django.vector.VectorField",
    "بجفيكتور_دجانجو_فيكتور_فيكتور_فيلد_إلى_بيثون": "pgvector.django.vector.VectorField.to_python",
    "بجفيكتور_دجانجو_فيكتور_فيكتور_فيلد_جلب_بريب_قيمة": "pgvector.django.vector.VectorField.get_prep_value",
    "بجفيكتور_دجانجو_فيكتور_فيكتور_فيلد_دب_نوع": "pgvector.django.vector.VectorField.db_type",
    "بجفيكتور_دجانجو_فيكتور_فيكتور_فيلد_ديكونستروكت": "pgvector.django.vector.VectorField.deconstruct",
    "بجفيكتور_دجانجو_فيكتور_فيكتور_فيلد_فروم_دب_قيمة": "pgvector.django.vector.VectorField.from_db_value",
    "بجفيكتور_دجانجو_فيكتور_فيكتور_فيلد_فورمفيلد": "pgvector.django.vector.VectorField.formfield",
    "بجفيكتور_دجانجو_فيكتور_فيكتور_فيلد_قيمة_إلى_نص": "pgvector.django.vector.VectorField.value_to_string",
    "بجفيكتور_دجانجو_هالفيك_هالف_فيكتور_فورم_فيلد": "pgvector.django.halfvec.HalfVectorFormField",
    "بجفيكتور_دجانجو_هالفيك_هالف_فيكتور_فورم_فيلد_إلى_بيثون": "pgvector.django.halfvec.HalfVectorFormField.to_python",
    "بجفيكتور_دجانجو_هالفيك_هالف_فيكتور_فيلد": "pgvector.django.halfvec.HalfVectorField",
    "بجفيكتور_دجانجو_هالفيك_هالف_فيكتور_فيلد_إلى_بيثون": "pgvector.django.halfvec.HalfVectorField.to_python",
    "بجفيكتور_دجانجو_هالفيك_هالف_فيكتور_فيلد_جلب_بريب_قيمة": "pgvector.django.halfvec.HalfVectorField.get_prep_value",
    "بجفيكتور_دجانجو_هالفيك_هالف_فيكتور_فيلد_دب_نوع": "pgvector.django.halfvec.HalfVectorField.db_type",
    "بجفيكتور_دجانجو_هالفيك_هالف_فيكتور_فيلد_ديكونستروكت": "pgvector.django.halfvec.HalfVectorField.deconstruct",
    "بجفيكتور_دجانجو_هالفيك_هالف_فيكتور_فيلد_فروم_دب_قيمة": "pgvector.django.halfvec.HalfVectorField.from_db_value",
    "بجفيكتور_دجانجو_هالفيك_هالف_فيكتور_فيلد_فورمفيلد": "pgvector.django.halfvec.HalfVectorField.formfield",
    "بجفيكتور_دجانجو_هالفيك_هالف_فيكتور_فيلد_قيمة_إلى_نص": "pgvector.django.halfvec.HalfVectorField.value_to_string",
    "بجفيكتور_دجانجو_يكستينسيونس_فيكتور_يكستينسيون": "pgvector.django.extensions.VectorExtension",
    "بجفيكتور_دجانجو_ينديكسيس_هنسو_فهرس": "pgvector.django.indexes.HnswIndex",
    "بجفيكتور_دجانجو_ينديكسيس_هنسو_فهرس_جلب_ويث_بارامس": "pgvector.django.indexes.HnswIndex.get_with_params",
    "بجفيكتور_دجانجو_ينديكسيس_هنسو_فهرس_ديكونستروكت": "pgvector.django.indexes.HnswIndex.deconstruct",
    "بجفيكتور_دجانجو_ينديكسيس_يفلات_فهرس": "pgvector.django.indexes.IvfflatIndex",
    "بجفيكتور_دجانجو_ينديكسيس_يفلات_فهرس_جلب_ويث_بارامس": "pgvector.django.indexes.IvfflatIndex.get_with_params",
    "بجفيكتور_دجانجو_ينديكسيس_يفلات_فهرس_ديكونستروكت": "pgvector.django.indexes.IvfflatIndex.deconstruct",
    "بجفيكتور_سبارسيفيك_سبارس_فيكتور": "pgvector.sparsevec.SparseVector",
    "بجفيكتور_سبارسيفيك_سبارس_فيكتور_إلى_بيناري": "pgvector.sparsevec.SparseVector.to_binary",
    "بجفيكتور_سبارسيفيك_سبارس_فيكتور_إلى_قائمة": "pgvector.sparsevec.SparseVector.to_list",
    "بجفيكتور_سبارسيفيك_سبارس_فيكتور_إلى_كو": "pgvector.sparsevec.SparseVector.to_coo",
    "بجفيكتور_سبارسيفيك_سبارس_فيكتور_إلى_نص": "pgvector.sparsevec.SparseVector.to_text",
    "بجفيكتور_سبارسيفيك_سبارس_فيكتور_إلى_نومبي": "pgvector.sparsevec.SparseVector.to_numpy",
    "بجفيكتور_سبارسيفيك_سبارس_فيكتور_ديمينسيونس": "pgvector.sparsevec.SparseVector.dimensions",
    "بجفيكتور_سبارسيفيك_سبارس_فيكتور_فروم_بيناري": "pgvector.sparsevec.SparseVector.from_binary",
    "بجفيكتور_سبارسيفيك_سبارس_فيكتور_فروم_نص": "pgvector.sparsevec.SparseVector.from_text",
    "بجفيكتور_سبارسيفيك_سبارس_فيكتور_قيم": "pgvector.sparsevec.SparseVector.values",
    "بجفيكتور_سبارسيفيك_سبارس_فيكتور_ينديسيس": "pgvector.sparsevec.SparseVector.indices",
    "بجفيكتور_سبارسيفيك_سينتينيل": "pgvector.sparsevec.Sentinel",
    "بجفيكتور_سقلالتشيمي_بيت_BIT": "pgvector.sqlalchemy.bit.BIT",
    "بجفيكتور_سقلالتشيمي_بيت_BIT_بروسيس_بيند_بارام": "pgvector.sqlalchemy.bit.BIT.process_bind_param",
    "بجفيكتور_سقلالتشيمي_سبارسيفيك_سبارسيفيك": "pgvector.sqlalchemy.sparsevec.SPARSEVEC",
    "بجفيكتور_سقلالتشيمي_سبارسيفيك_سبارسيفيك_بيند_بروسيسور": "pgvector.sqlalchemy.sparsevec.SPARSEVEC.bind_processor",
    "بجفيكتور_سقلالتشيمي_سبارسيفيك_سبارسيفيك_جلب_كول_سبيك": "pgvector.sqlalchemy.sparsevec.SPARSEVEC.get_col_spec",
    "بجفيكتور_سقلالتشيمي_سبارسيفيك_سبارسيفيك_ليتيرال_بروسيسور": "pgvector.sqlalchemy.sparsevec.SPARSEVEC.literal_processor",
    "بجفيكتور_سقلالتشيمي_سبارسيفيك_سبارسيفيك_نتيجة_بروسيسور": "pgvector.sqlalchemy.sparsevec.SPARSEVEC.result_processor",
    "بجفيكتور_سقلالتشيمي_فونكتيونس_افج": "pgvector.sqlalchemy.functions.avg",
    "بجفيكتور_سقلالتشيمي_فيكتور_فيكتور": "pgvector.sqlalchemy.vector.VECTOR",
    "بجفيكتور_سقلالتشيمي_فيكتور_فيكتور_بيند_بروسيسور": "pgvector.sqlalchemy.vector.VECTOR.bind_processor",
    "بجفيكتور_سقلالتشيمي_فيكتور_فيكتور_جلب_كول_سبيك": "pgvector.sqlalchemy.vector.VECTOR.get_col_spec",
    "بجفيكتور_سقلالتشيمي_فيكتور_فيكتور_ليتيرال_بروسيسور": "pgvector.sqlalchemy.vector.VECTOR.literal_processor",
    "بجفيكتور_سقلالتشيمي_فيكتور_فيكتور_نتيجة_بروسيسور": "pgvector.sqlalchemy.vector.VECTOR.result_processor",
    "بجفيكتور_سقلالتشيمي_هالفيك_هالفيك": "pgvector.sqlalchemy.halfvec.HALFVEC",
    "بجفيكتور_سقلالتشيمي_هالفيك_هالفيك_بيند_بروسيسور": "pgvector.sqlalchemy.halfvec.HALFVEC.bind_processor",
    "بجفيكتور_سقلالتشيمي_هالفيك_هالفيك_جلب_كول_سبيك": "pgvector.sqlalchemy.halfvec.HALFVEC.get_col_spec",
    "بجفيكتور_سقلالتشيمي_هالفيك_هالفيك_ليتيرال_بروسيسور": "pgvector.sqlalchemy.halfvec.HALFVEC.literal_processor",
    "بجفيكتور_سقلالتشيمي_هالفيك_هالفيك_نتيجة_بروسيسور": "pgvector.sqlalchemy.halfvec.HALFVEC.result_processor",
    "بجفيكتور_فيكتور_فيكتور": "pgvector.vector.Vector",
    "بجفيكتور_فيكتور_فيكتور_إلى_بيناري": "pgvector.vector.Vector.to_binary",
    "بجفيكتور_فيكتور_فيكتور_إلى_قائمة": "pgvector.vector.Vector.to_list",
    "بجفيكتور_فيكتور_فيكتور_إلى_نص": "pgvector.vector.Vector.to_text",
    "بجفيكتور_فيكتور_فيكتور_إلى_نومبي": "pgvector.vector.Vector.to_numpy",
    "بجفيكتور_فيكتور_فيكتور_ديمينسيونس": "pgvector.vector.Vector.dimensions",
    "بجفيكتور_فيكتور_فيكتور_فروم_بيناري": "pgvector.vector.Vector.from_binary",
    "بجفيكتور_فيكتور_فيكتور_فروم_نص": "pgvector.vector.Vector.from_text",
    "بجفيكتور_هالفيك_هالف_فيكتور": "pgvector.halfvec.HalfVector",
    "بجفيكتور_هالفيك_هالف_فيكتور_إلى_بيناري": "pgvector.halfvec.HalfVector.to_binary",
    "بجفيكتور_هالفيك_هالف_فيكتور_إلى_قائمة": "pgvector.halfvec.HalfVector.to_list",
    "بجفيكتور_هالفيك_هالف_فيكتور_إلى_نص": "pgvector.halfvec.HalfVector.to_text",
    "بجفيكتور_هالفيك_هالف_فيكتور_إلى_نومبي": "pgvector.halfvec.HalfVector.to_numpy",
    "بجفيكتور_هالفيك_هالف_فيكتور_ديمينسيونس": "pgvector.halfvec.HalfVector.dimensions",
    "بجفيكتور_هالفيك_هالف_فيكتور_فروم_بيناري": "pgvector.halfvec.HalfVector.from_binary",
    "بجفيكتور_هالفيك_هالف_فيكتور_فروم_نص": "pgvector.halfvec.HalfVector.from_text",
}

PGVECTOR_CONSTS = {
    "بجفيكتور_بيت_TYPE_تشيكينج": "pgvector.bit.TYPE_CHECKING",
    "بجفيكتور_سبارسيفيك_TYPE_تشيكينج": "pgvector.sparsevec.TYPE_CHECKING",
    "بجفيكتور_فيكتور_TYPE_تشيكينج": "pgvector.vector.TYPE_CHECKING",
    "بجفيكتور_هالفيك_TYPE_تشيكينج": "pgvector.halfvec.TYPE_CHECKING",
}

IMPORT_MODULES = ['pgvector', 'pgvector.asyncpg.register', 'pgvector.bit', 'pgvector.django.bit', 'pgvector.django.extensions', 'pgvector.django.functions', 'pgvector.django.halfvec', 'pgvector.django.indexes', 'pgvector.django.sparsevec', 'pgvector.django.vector', 'pgvector.halfvec', 'pgvector.peewee.bit', 'pgvector.peewee.halfvec', 'pgvector.peewee.sparsevec', 'pgvector.peewee.vector', 'pgvector.psycopg.bit', 'pgvector.psycopg.halfvec', 'pgvector.psycopg.register', 'pgvector.psycopg.sparsevec', 'pgvector.psycopg.vector', 'pgvector.psycopg2.halfvec', 'pgvector.psycopg2.register', 'pgvector.psycopg2.sparsevec', 'pgvector.psycopg2.vector', 'pgvector.sparsevec', 'pgvector.sqlalchemy.bit', 'pgvector.sqlalchemy.functions', 'pgvector.sqlalchemy.halfvec', 'pgvector.sqlalchemy.sparsevec', 'pgvector.sqlalchemy.vector', 'pgvector.vector']
IMPORT_CHECK = r"(?<![\w.])(?:pgvector)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PGVECTOR_HELP = [
    "# pgvector - مكتبة pgvector للغة APL",
]

_PGVECTOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pgvector_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PGVECTOR_CONSTS:
        return PGVECTOR_CONSTS[word]
    if word in PGVECTOR_FUNCS:
        return PGVECTOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PGVECTOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PGVECTOR_TOKEN.sub(_pgvector_replace, text)
