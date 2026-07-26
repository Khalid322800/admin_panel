from aiogram import Router, F

from aiogram.types import (
    Message,
    CallbackQuery,
    InlineKeyboardMarkup,
    InlineKeyboardButton
)

from aiogram.filters import Command


from permissions import (
    is_admin,
    has_permission
)



router = Router()



# =========================
# لوحة الإدارة الرئيسية
# =========================

def admin_keyboard():


    return InlineKeyboardMarkup(

        inline_keyboard=[


            [

                InlineKeyboardButton(

                    text="📺 إدارة الكرتونات",

                    callback_data="admin_cartoons"

                )

            ],


            [

                InlineKeyboardButton(

                    text="🎞 إدارة الحلقات",

                    callback_data="admin_episodes"

                )

            ],


            [

                InlineKeyboardButton(

                    text="📥 مراجعة الحلقات",

                    callback_data="review_episodes"

                )

            ],


            [

                InlineKeyboardButton(

                    text="📂 المصادر",

                    callback_data="admin_sources"

                )

            ],


            [

                InlineKeyboardButton(

                    text="👥 المستخدمين",

                    callback_data="admin_users"

                )

            ],


            [

                InlineKeyboardButton(

                    text="📊 الإحصائيات",

                    callback_data="admin_stats"

                )

            ],


            [

                InlineKeyboardButton(

                    text="⚙ الإعدادات",

                    callback_data="admin_settings"

                )

            ]

        ]

    )



# =========================
# أمر الإدارة
# =========================

@router.message(
    Command("admin")
)
async def admin_panel(

    message: Message

):


    user_id = message.from_user.id



    if not is_admin(user_id):


        await message.answer(

            "❌ لا تملك صلاحية دخول لوحة الإدارة"

        )

        return



    await message.answer(

        """

🛠 لوحة الإدارة

مرحباً بك في مركز التحكم 🎬


اختر القسم:

        """,

        reply_markup=admin_keyboard()

    )



# =========================
# أزرار الإدارة
# =========================

@router.callback_query(
    F.data.startswith("admin_")
)
async def admin_buttons(

    callback: CallbackQuery

):


    user_id = callback.from_user.id



    if not is_admin(user_id):


        await callback.answer(

            "❌ غير مصرح",

            show_alert=True

        )

        return



    data = callback.data



    # =====================
    # الكرتونات
    # =====================

    if data == "admin_cartoons":


        if not has_permission(

            user_id,

            "manage_cartoons"

        ):


            await callback.answer(

                "لا تملك الصلاحية",

                show_alert=True

            )

            return



        await callback.message.answer(

            """

📺 إدارة الكرتونات


➕ إضافة كرتون

✏ تعديل كرتون

🗑 حذف كرتون

📋 قائمة الكرتونات

            """

        )



    # =====================
    # الحلقات
    # =====================

    elif data == "admin_episodes":


        if not has_permission(

            user_id,

            "manage_episodes"

        ):


            await callback.answer(

                "لا تملك الصلاحية",

                show_alert=True

            )

            return



        await callback.message.answer(

            """

🎞 إدارة الحلقات


➕ إضافة حلقة

✏ تعديل حلقة

🗑 حذف حلقة


            """

        )



    # =====================
    # مراجعة Collector
    # =====================

    elif data == "review_episodes":


        await callback.message.answer(

            """

📥 مراجعة الحلقات


لا توجد حلقات جديدة حالياً.

عند وصول حلقة من Collector
ستظهر هنا للموافقة أو الرفض.

            """

        )



    # =====================
    # المصادر
    # =====================

    elif data == "admin_sources":


        await callback.message.answer(

            """

📂 إدارة المصادر


➕ إضافة مصدر

📋 عرض المصادر

🗑 حذف مصدر

🔄 مزامنة

            """

        )



    # =====================
    # المستخدمين
    # =====================

    elif data == "admin_users":


        await callback.message.answer(

            """

👥 إدارة المستخدمين


📋 قائمة المستخدمين

🚫 حظر مستخدم

✅ فك الحظر

            """

        )



    # =====================
    # الإحصائيات
    # =====================

    elif data == "admin_stats":


        await callback.message.answer(

            """

📊 إحصائيات المنصة


👥 المستخدمون:
0


🎬 الكرتونات:
0


🎞 الحلقات:
0


🔥 الأكثر مشاهدة:
لا يوجد

            """

        )



    # =====================
    # الإعدادات
    # =====================

    elif data == "admin_settings":


        await callback.message.answer(

            """

⚙ الإعدادات


🔔 الإشعارات

🔐 الحماية

💾 النسخ الاحتياطي

            """

        )



    await callback.answer()