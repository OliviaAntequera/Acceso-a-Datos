from typing import Optional

from sqlalchemy import create_engine, select
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, Session

# Conectar con la base de datos
engine = create_engine("sqlite:///biblioteca.db")

# Clase Base
class Base(DeclarativeBase):
    pass

# Clase Libro y anotaciones
class Libro(Base):
    __tablename__ = "libros"

    id: Mapped[int] = mapped_column(primary_key=True)
    titulo: Mapped[str]
    autor: Mapped[str]
    paginas: Mapped[Optional[int]]

# Crear tabla
Base.metadata.create_all(engine)

with Session(engine) as session:

    # Guardar libros
    session.add(Libro(titulo="Don Quijote de la Mancha", autor="Miguel de Cervantes", paginas=1250))
    session.add(Libro(titulo="La casa de los espíritus", autor="Isabel Allende", paginas=480))
    session.add(Libro(titulo="Platero y yo", autor="Juan Ramón Jiménez"))
    session.commit()

    # Consultar libros
    libro = session.get(Libro, 1)
    print(libro.titulo, "-", libro.autor)

    for libro in session.scalars(select(Libro).where(Libro.paginas > 400)):
        print(libro.titulo, libro.paginas)

    # Actualizar libro
    platero = session.get(Libro, 3)
    platero.paginas = 150
    session.commit()

    # Eliminar libro
    casa = session.get(Libro, 2)
    session.delete(casa)
    session.commit()

    # Mostrar estado final
    for libro in session.scalars(select(Libro)):
        print(libro.id, libro.titulo, libro.paginas)