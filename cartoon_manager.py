from aiogram import Router, F

from aiogram.types import (
    CallbackQuery,
    Message,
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
    fetch_one,
    execute_query
)



router = Router()



# =========================
# حالات إضافة الكرتون
# =========================

class CartoonStates(StatesGroup):

    waiting_name = State()

    waiting_description = State()

    waiting_category = State()

    waiting_image = State()



# =========================
# قائمة إدارة الكرتونات
# =========================

def cartoons_menu():


    return InlineKeyboardMarkup(

        inline_keyboard=[

            [

                InlineKeyboardButton(

                    text="➕ إضافة كرتون",

                    callback_data="add_cartoon"

                )

            ],

            [

                InlineKeyboardButton(

                    text="📋 عرض الكرتونات",

                    callback_data="list_cartoons"

                )

            ],

            [

                InlineKeyboardButton(

                    text="🔎 بحث",

                    callback_data="search_cartoon"

                )

            ]

        ]

    )



# =========================
# فتح إدارة الكرتونات
# =========================

@router.callback_query(
    F.data == "admin_cartoons"
)
async def cartoon_manager(

    callback: CallbackQuery

):


    if not has_permission(

        callback.from_user.id,

        "manage_cartoons"

    ):

        await callback.answer(

            "❌ لا توجد صلاحية",

            show_alert=True

        )

        return



    await callback.message.answer(

        """

📺 إدارة الكرتونات


اختر العملية:

        """,

        reply_markup=cartoons_menu()

    )


    await callback.answer()



# =========================
# بدء إضافة كرتون
# =========================

@router.callback_query(
    F.data == "add_cartoon"
)
async def start_add_cartoon(

    callback: CallbackQuery,

    state:FSMContext

):


    await state.set_state(

        CartoonStates.waiting_name

    )



    await callback.message.answer(

        """

📺 أرسل اسم الكرتون:

مثال:

بن تن

        """

    )


    await callback.answer()



# =========================
# استقبال الاسم
# =========================

@router.message(
    CartoonStates.waiting_name
)
async def cartoon_name(

    message: Message,

    state:FSMContext

):


    await state.update_data(

        name=message.text

    )



    await state.set_state(

        CartoonStates.waiting_description

    )



    await message.answer(

        "📝 أرسل وصف الكرتون:"

    )



# =========================
# استقبال الوصف
# =========================

@router.message(
    CartoonStates.waiting_description
)
async def cartoon_description(

    message: Message,

    state:FSMContext

):


    await state.update_data(

        description=message.text

    )



    await state.set_state(

        CartoonStates.waiting_category

    )



    await message.answer(

        "📂 أرسل التصنيف:"

    )



# =========================
# استقبال التصنيف
# =========================

@router.message(
    CartoonStates.waiting_category
)
async def cartoon_category(

    message: Message,

    state:FSMContext

):


    await state.update_data(

        category=message.text

    )


    await state.set_state(

        CartoonStates.waiting_image

    )


    await message.answer(

        """

🖼 أرسل صورة الكرتون

أو اكتب:

بدون

        """

    )



# =========================
# حفظ الكرتون
# =========================

@router.message(
CartoonStates.waiting_image
)
async def save_cartoon(

    message: Message,

    state:FSMContext

):


    data = await state.get_data()



    image = None



    if message.text != "بدون":


        image = message.text



    execute_query(

        """

        INSERT INTO cartoons

        (

        name,

        description,

        image,

        created_at

        )

        VALUES

        (

        ?,

        ?,

        ?,

        datetime('now')

        )

        """,

        (

            data["name"],

            data["description"],

            image

        )

    )



    await state.clear()



    await message.answer(

        """

✅ تم إضافة الكرتون بنجاح


🎬 الاسم:
{}


📂 التصنيف:
{}

        """.format(

            data["name"],

            data["category"]

        )

    )



# =========================
# عرض الكرتونات
# =========================

@router.callback_query(
F.data == "list_cartoons"
)
async def list_cartoons(

    callback:CallbackQuery

):


    cartoons = fetch_all(

        """

        SELECT

        id,

        name

        FROM cartoons

        ORDER BY id DESC

        LIMIT 30

        """

    )



    if not cartoons:


        await callback.message.answer(

            "❌ لا توجد كرتونات"

        )

        return



    buttons=[]



    for cartoon in cartoons:


        buttons.append(

            [

                InlineKeyboardButton(

                    text=f"🎬 {cartoon[1]}",

                    callback_data=f"edit_cartoon_{cartoon[0]}"

                )

            ]

        )



    await callback.message.answer(

        "📺 قائمة الكرتونات:",

        reply_markup=

        InlineKeyboardMarkup(

            inline_keyboard=buttons

        )

    )


    await callback.answer()



# =========================
# حذف كرتون
# =========================

@router.callback_query(
F.data.startswith("delete_cartoon_")
)
async def delete_cartoon(

    callback:CallbackQuery

):


    cartoon_id = int(

        callback.data.split("_")[2]

    )



    execute_query(

        """

        DELETE FROM cartoons

        WHERE id = ?

        """,

        (

            cartoon_id,

        )

    )



    await callback.answer(

        "🗑 تم حذف الكرتون"

    )