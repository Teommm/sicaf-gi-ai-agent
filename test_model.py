from app.core.database.models.user import User


def main():

    user = User(
        full_name="Administrador SICAF",
        email="admin@sicaf.com",
        password_hash="hash123456",
    )

    print("=" * 60)
    print("Modelo User creado correctamente")
    print("=" * 60)

    print(f"Nombre     : {user.full_name}")
    print(f"Correo     : {user.email}")
    print(f"Activo     : {user.is_active}")
    print(f"Creado     : {user.created_at}")

    print("=" * 60)

    print(user)


if __name__ == "__main__":
    main()