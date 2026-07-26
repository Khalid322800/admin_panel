from aiogram import Router, F

from aiogram.types import (
    CallbackQuery,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
    Message
)


from database.database import (
    fetch_all,
    fetch_one,
    execute_query
)


from permissions import (
    has_permission
)


from datetime import datetime



router = Router()



# =========================
# أزرار المراجعة
# =========================

def review_keyboard(
    episode_id
):


    return InlineKeyboardMarkup(

        inline_keyboard=[


            [

                InlineKeyboardButton(

                    text="✅ نشر الحلقة",

                    callback_data=f"approve_{episode_id}"

                )

            ],


            [

                InlineKeyboardButton(

                    text="✏ تعديل",

                    callback_data=f"edit_review_{episode_id}"

                )

            ],


            [

                InlineKeyboardButton(

                    text="❌ رفض",

                    callback_data=f"reject_{episode_id}"

                )

            ]

        ]

    )



# =========================
# عرض الحلقات المعلقة
# =========================

@router.callback_query(
    F.data == "review_episodes"
)
async def pending_episodes(

    callback: CallbackQuery

):


    user_id = callback.from_user.id



    if not has_permission(

        user_id,

        "review"

    ):


        await callback.answer(

            "❌ لا تملك صلاحية المراجعة",

            show_alert=True

        )

        return



    episodes = fetch_all(

        """

        SELECT

        id,

        cartoon_id,

        season,

        episode_number,

        quality,

        language


        FROM episodes


        WHERE status='pending'


        ORDER BY id DESC

        """

    )



    if not episodes:


        await callback.message.answer(

            """

📥 لا توجد حلقات بانتظار المراجعة

            """

        )

        return



    for ep in episodes:


        text = f"""

📥 حلقة جديدة


🎬 الكرتون:
ID {ep[1]}


📺 الموسم:
{ep[2]}


🎞 الحلقة:
{ep[3]}


🎥 الجودة:
{ep[4]}


🌍 اللغة:
{ep[5]}


الحالة:
بانتظار الموافقة

"""


        await callback.message.answer(

            text,

            reply_markup=

            review_keyboard(

                ep[0]

            )

        )



    await callback.answer()



# =========================
# نشر الحلقة
# =========================

@router.callback_query(
F.data.startswith("approve_")
)
async def approve_episode(

    callback: CallbackQuery

):


    episode_id = int(

        callback.data.split("_")[1]

    )



    user_id = callback.from_user.id



    if not has_permission(

        user_id,

        "review"

    ):


        await callback.answer(

            "غير مصرح",

            show_alert=True

        )

        return



    execute_query(

        """

        UPDATE episodes


        SET

        status='approved',

        approved_by=?,

        approved_at=?


        WHERE id=?


        """,

        (

            user_id,

            datetime.now(),

            episode_id

        )

    )



    await callback.message.answer(

        """

✅ تم نشر الحلقة بنجاح


🎬 أصبحت متاحة للمستخدمين

        """

    )



    await callback.answer()



# =========================
# رفض الحلقة
# =========================

@router.callback_query(
F.data.startswith("reject_")
)
async def reject_episode(

    callback:CallbackQuery

):


    episode_id=int(

        callback.data.split("_")[1]

    )


    user_id=callback.from_user.id



    execute_query(

        """

        UPDATE episodes


        SET

        status='rejected',

        approved_by=?


        WHERE id=?

        """,

        (

            user_id,

            episode_id

        )

    )



    await callback.message.answer(

        """

❌ تم رفض الحلقة

        """

    )


    await callback.answer()



# =========================
# حذف الحلقة نهائياً
# =========================

@router.callback_query(
F.data.startswith("delete_review_")
)
async def delete_episode(

    callback:CallbackQuery

):


    episode_id=int(

        callback.data.split("_")[2]

    )



    execute_query(

        """

        DELETE FROM episodes

        WHERE id=?

        """,

        (

            episode_id,

        )

    )


    await callback.message.answer(

        "🗑 تم حذف الحلقة"

    )


    await callback.answer()