from aiogram import Router, F

from aiogram.types import (
    Message,
    CallbackQuery,
    InlineKeyboardMarkup,
    InlineKeyboardButton
)

from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import (
    State,
    StatesGroup
)


from permissions import has_permission


from database.database import (
    fetch_all,
    execute_query
)



router = Router()



# =========================
# حالات إضافة الحلقة
# =========================

class EpisodeStates(StatesGroup):

    cartoon_id = State()

    season = State()

    episode_number = State()

    quality = State()

    language = State()

    video = State()



# =========================
# قائمة الحلقات
# =========================

def episode_menu():

    return InlineKeyboardMarkup(

        inline_keyboard=[

            [

                InlineKeyboardButton(

                    text="➕ إضافة حلقة",

                    callback_data="add_episode"

                )

            ],

            [

                InlineKeyboardButton(

                    text="📋 عرض الحلقات",

                    callback_data="list_episodes"

                )

            ]

        ]

    )



# =========================
# فتح إدارة الحلقات
# =========================

@router.callback_query(
    F.data == "admin_episodes"
)
async def episode_manager(

    callback: CallbackQuery

):


    if not has_permission(

        callback.from_user.id,

        "manage_episodes"

    ):


        await callback.answer(

            "❌ لا توجد صلاحية",

            show_alert=True

        )

        return



    await callback.message.answer(

        """

🎞 إدارة الحلقات


اختر العملية:

        """,

        reply_markup=episode_menu()

    )


    await callback.answer()



# =========================
# بدء إضافة حلقة
# =========================

@router.callback_query(
    F.data == "add_episode"
)
async def add_episode_start(

    callback: CallbackQuery,

    state: FSMContext

):


    await state.set_state(

        EpisodeStates.cartoon_id

    )


    await callback.message.answer(

        """

🎬 أرسل رقم الكرتون

مثال:

1

        """

    )


    await callback.answer()



# =========================
# استقبال ID الكرتون
# =========================

@router.message(
    EpisodeStates.cartoon_id
)
async def get_cartoon_id(

    message: Message,

    state:FSMContext

):


    await state.update_data(

        cartoon_id=int(message.text)

    )


    await state.set_state(

        EpisodeStates.season

    )


    await message.answer(

        "📺 أرسل رقم الموسم"

    )



# =========================
# الموسم
# =========================

@router.message(
    EpisodeStates.season
)
async def get_season(

    message: Message,

    state:FSMContext

):


    await state.update_data(

        season=int(message.text)

    )


    await state.set_state(

        EpisodeStates.episode_number

    )


    await message.answer(

        "🎞 أرسل رقم الحلقة"

    )



# =========================
# رقم الحلقة
# =========================

@router.message(
EpisodeStates.episode_number
)
async def get_episode_number(

    message: Message,

    state:FSMContext

):


    await state.update_data(

        episode_number=int(message.text)

    )


    await state.set_state(

        EpisodeStates.quality

    )


    await message.answer(

        """

🎥 أرسل الجودة

مثال:

1080p

        """

    )



# =========================
# الجودة
# =========================

@router.message(
EpisodeStates.quality
)
async def get_quality(

    message: Message,

    state:FSMContext

):


    await state.update_data(

        quality=message.text

    )


    await state.set_state(

        EpisodeStates.language

    )


    await message.answer(

        """

🌍 أرسل اللغة

مثال:

عربي

        """

    )



# =========================
# اللغة
# =========================

@router.message(
EpisodeStates.language
)
async def get_language(

    message: Message,

    state:FSMContext

):


    await state.update_data(

        language=message.text

    )


    await state.set_state(

        EpisodeStates.video

    )


    await message.answer(

        """

🎬 الآن أرسل ملف الفيديو

mp4 / mkv

        """

    )



# =========================
# استقبال الفيديو وحفظ الحلقة
# =========================

@router.message(
EpisodeStates.video,
F.video
)
async def save_episode(

    message: Message,

    state:FSMContext

):


    data = await state.get_data()



    file_id = message.video.file_id



    execute_query(

        """

        INSERT INTO episodes

        (

        cartoon_id,

        season,

        episode_number,

        telegram_file_id,

        quality,

        language,

        views

        )


        VALUES

        (?,?,?,?,?,?,0)

        """,

        (

            data["cartoon_id"],

            data["season"],

            data["episode_number"],

            file_id,

            data["quality"],

            data["language"]

        )

    )



    await state.clear()



    await message.answer(

        """

✅ تمت إضافة الحلقة بنجاح


📺 الموسم:
{}


🎞 الحلقة:
{}


🎥 الجودة:
{}


🌍 اللغة:
{}

        """.format(

            data["season"],

            data["episode_number"],

            data["quality"],

            data["language"]

        )

    )



# =========================
# عرض الحلقات
# =========================

@router.callback_query(
F.data=="list_episodes"
)
async def list_episodes(

    callback:CallbackQuery

):


    episodes = fetch_all(

        """

        SELECT

        id,

        cartoon_id,

        season,

        episode_number

        FROM episodes

        ORDER BY id DESC

        LIMIT 50

        """

    )


    if not episodes:


        await callback.message.answer(

            "❌ لا توجد حلقات"

        )

        return



    text="🎞 آخر الحلقات:\n\n"



    for ep in episodes:


        text += (

            f"ID:{ep[0]} | "

            f"كرتون:{ep[1]} | "

            f"S{ep[2]} "

            f"E{ep[3]}\n"

        )



    await callback.message.answer(

        text

    )


    await callback.answer()