from aiogram import Router

from aiogram.types import Message

from aiogram.filters import Command


from permissions import (
    is_admin,
    has_permission
)


router = Router()



# =========================
# إضافة كرتون
# =========================

@router.message(
    Command("add_cartoon")
)
async def add_cartoon_command(

    message: Message

):


    user_id = message.from_user.id



    if not has_permission(

        user_id,

        "manage_cartoons"

    ):


        await message.answer(

            "❌ لا تملك صلاحية إضافة كرتون"

        )

        return



    await message.answer(

        """

📺 إضافة كرتون جديد


أرسل البيانات بهذا الشكل:


الاسم:
الوصف:
التصنيف:
الصورة:


مثال:

الاسم: بن تن

الوصف: مغامرات بن تن

التصنيف: أكشن

الصورة: رابط الصورة

        """

    )



# =========================
# إضافة حلقة
# =========================

@router.message(
    Command("add_episode")
)
async def add_episode_command(

    message: Message

):


    user_id = message.from_user.id



    if not has_permission(

        user_id,

        "add_episode"

    ) and not has_permission(

        user_id,

        "manage_episodes"

    ):


        await message.answer(

            "❌ لا تملك صلاحية إضافة حلقات"

        )

        return



    await message.answer(

        """

🎞 إضافة حلقة جديدة


أرسل:


الكرتون:
الموسم:
رقم الحلقة:
الجودة:
اللغة:
الفيديو:


        """

    )



# =========================
# إضافة مصدر
# =========================

@router.message(
    Command("add_source")
)
async def add_source_command(

    message: Message

):


    user_id = message.from_user.id



    if not is_admin(

        user_id

    ):


        await message.answer(

            "❌ غير مصرح"

        )

        return



    await message.answer(

        """

📥 إضافة مصدر جديد


أرسل معرف القناة أو المجموعة:


مثال:

@cartoon_channel


        """

    )



# =========================
# الإحصائيات
# =========================

@router.message(
    Command("stats")
)
async def stats_command(

    message: Message

):


    user_id = message.from_user.id



    if not is_admin(

        user_id

    ):


        await message.answer(

            "❌ غير مصرح"

        )

        return



    await message.answer(

        """

📊 إحصائيات المنصة


👥 المستخدمون:
سيتم جلب العدد من قاعدة البيانات


🎬 الكرتونات:
سيتم جلب العدد


🎞 الحلقات:
سيتم جلب العدد


🔥 الأكثر مشاهدة:
سيتم حسابه


        """

    )



# =========================
# إرسال جماعي
# =========================

@router.message(
    Command("broadcast")
)
async def broadcast_command(

    message: Message

):


    user_id = message.from_user.id



    if not is_admin(

        user_id

    ):


        await message.answer(

            "❌ غير مصرح"

        )

        return



    await message.answer(

        """

📢 نظام الإرسال الجماعي


أرسل الرسالة التي تريد إرسالها للمستخدمين.


سيتم إضافة نظام التأكيد والحماية لاحقاً.


        """

    )



# =========================
# معلومات النظام
# =========================

@router.message(
    Command("system")
)
async def system_command(

    message: Message

):


    user_id = message.from_user.id



    if not is_admin(

        user_id

    ):


        return



    await message.answer(

        """

⚙ معلومات النظام


🤖 Bot:
Cartoon Platform


🧠 Collector:
Active


🗄 Database:
SQLite


🔐 Security:
Enabled


        """

    )