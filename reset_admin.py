from utils.authentication import hash_password
from utils.database import get_connection
import getpass

email = input("Enter your admin email: ").strip().lower()
new_password = input("Enter your new password: ")

if not email or not new_password:
    print("Email and password are required.")

else:
    conn = get_connection()

    admin = conn.execute(
        """
        SELECT id FROM users
        WHERE LOWER(email) = ?
        AND role = 'admin'
        """,
        (email,)
    ).fetchone()

    if admin:
        hashed_password = hash_password(new_password)

        conn.execute(
            "UPDATE users SET password = ? WHERE id = ?",
            (hashed_password, admin["id"])
        )

        conn.commit()
        print("Admin password reset successfully!")

    else:
        print("Admin account not found.")

    conn.close()