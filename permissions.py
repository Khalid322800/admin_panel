import sqlite3



DATABASE_NAME = "cartoon_platform.db"



# =========================
# الاتصال بقاعدة البيانات
# =========================

def connect():

    return sqlite3.connect(
        DATABASE_NAME
    )



# =========================
# الحصول على بيانات الأدمن
# =========================

def get_admin(
    telegram_id
):


    db = connect()

    cursor = db.cursor()



    cursor.execute(

        """
        SELECT *

        FROM admins

        WHERE telegram_id = ?

        """,

        (

            telegram_id,

        )

    )


    admin = cursor.fetchone()



    db.close()



    return admin



# =========================
# التحقق هل هو أدمن
# =========================

def is_admin(
    telegram_id
):


    admin = get_admin(

        telegram_id

    )


    if admin:

        return True



    return False



# =========================
# الحصول على الرتبة
# =========================

def get_role(
    telegram_id
):


    admin = get_admin(

        telegram_id

    )


    if admin:


        return admin[2]



    return None



# =========================
# فحص الصلاحية
# =========================

def has_permission(
    telegram_id,
    permission
):


    role = get_role(

        telegram_id

    )



    if not role:


        return False



    permissions = {



        "OWNER": [

            "all"

        ],


        "ADMIN": [

            "manage_cartoons",

            "manage_episodes",

            "manage_users",

            "broadcast"

        ],


        "MODERATOR": [

            "review",

            "manage_comments"

        ],


        "UPLOADER": [

            "add_episode"

        ]



    }



    if "all" in permissions.get(role, []):


        return True



    if permission in permissions.get(role, []):


        return True



    return False



# =========================
# إضافة أدمن
# =========================

def add_admin(
    telegram_id,
    role="ADMIN"
):


    db = connect()

    cursor = db.cursor()



    cursor.execute(

        """

        INSERT OR IGNORE INTO admins

        (

        telegram_id,

        role

        )

        VALUES

        (

        ?,

        ?

        )

        """,

        (

            telegram_id,

            role

        )

    )



    db.commit()

    db.close()



# =========================
# حذف أدمن
# =========================

def remove_admin(
    telegram_id
):


    db = connect()

    cursor = db.cursor()



    cursor.execute(

        """

        DELETE FROM admins

        WHERE telegram_id = ?

        """,

        (

            telegram_id,

        )

    )



    db.commit()

    db.close()