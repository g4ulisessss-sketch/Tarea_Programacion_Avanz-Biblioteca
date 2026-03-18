from Biblioteca import *


print("______________CARGANDO CATÁLOGO DE LIBROS________________")


L1 = Libro(101, "Python for Data Analysis", 2022, True, "Wes McKinney", "978-149", "Ciencia de Datos")
L2 = Libro(102, "Moneyball", 2003, True, "Michael Lewis", "978-039", "Deportes")
L3 = Libro(103, "One Piece Vol. 1", 1997, True, "Eiichiro Oda", "978-156", "Manga")
L4 = Libro(104, "Data Science from Scratch", 2019, True, "Joel Grus", "978-144", "Tecnología")
L5 = Libro(105, "The Office: The Untold Story", 2020, True, "Andy Greene", "978-152", "Biografía")
L6 = Libro(106, "Machine Learning con Scikit-Learn", 2020, True, "Aurelien Geron", "978-149", "Tecnología")
L7 = Libro(107, "El Juego Perfecto", 2008, True, "W. W. Norton", "978-038", "Deportes")
L8 = Libro(108, "One Piece Vol. 100", 2021, True, "Eiichiro Oda", "978-197", "Manga")
L9 = Libro(109, "Estadística Práctica para Data Scientists", 2021, True, "Peter Bruce", "978-149", "Ciencia de Datos")
L10 = Libro(110, "Breve Historia del Tiempo", 1988, True, "Stephen Hawking", "978-055", "Ciencia")

print(L1.mostrar_detalle())
print(L2.mostrar_detalle())
print(L3.mostrar_detalle())
print(L4.mostrar_detalle())
print(L5.mostrar_detalle())
print(L6.mostrar_detalle())
print(L7.mostrar_detalle())
print(L8.mostrar_detalle())
print(L9.mostrar_detalle())
print(L10.mostrar_detalle())


print("________________CARGANDO CATÁLOGO DIGITAL________________")

d1 = MaterialDigital(201, "Intro a Pandas (Videotutorial)", 2023, True, "MP4", "/descargas/pandas", 550.5)
d2 = MaterialDigital(202, "Bounty Rush Tier List", 2024, True, "PDF", "/descargas/br", 2.5)
d3 = MaterialDigital(203, "One Piece Film: Red OST", 2022, True, "MP3", "/descargas/ost", 120.0)
d4 = MaterialDigital(204, "The Office Mejores Momentos", 2021, True, "MP4", "/descargas/office", 850.0)
d5 = MaterialDigital(205, "Dataset Estadísticas MLB 2025", 2025, True, "CSV", "/descargas/mlb", 15.2)
d6 = MaterialDigital(206, "Guía de SQL Básico", 2020, True, "PDF", "/descargas/sql", 5.0)
d7 = MaterialDigital(207, "Curso de Python Avanzado", 2023, True, "MP4", "/descargas/py", 1024.0)
d8 = MaterialDigital(208, "Reglas Oficiales del Béisbol", 2024, True, "PDF", "/descargas/reglas", 3.8)
d9 = MaterialDigital(209, "Manual de Jupyter Notebooks", 2022, True, "PDF", "/descargas/jupyter", 8.4)
d10 = MaterialDigital(210, "Podcast: Hablemos de Data", 2025, True, "MP3", "/descargas/podcast", 45.0)

print(d1.mostrar_detalle())
print(d2.mostrar_detalle())
print(d3.mostrar_detalle())
print(d4.mostrar_detalle())
print(d5.mostrar_detalle())
print(d6.mostrar_detalle())
print(d7.mostrar_detalle())
print(d8.mostrar_detalle())
print(d9.mostrar_detalle())
print(d10.mostrar_detalle())


print("________________DANDO DE ALTA USUARIOS________________")

u1 = Usuario(301, "Gerardo Gonzalez", 3)
u2 = Usuario(302, "Carlos Romero", 5)
u3 = Usuario(303, "Maria Fernandez", 2)
u4 = Usuario(304, "Luis Ramirez", 4)
u5 = Usuario(305, "Ana Martinez", 3)
u6 = Usuario(306, "Roberto Sanchez", 5)
u7 = Usuario(307, "Sofia Lopez", 2)
u8 = Usuario(308, "Diego Hernandez", 10)
u9 = Usuario(309, "Valeria Torres", 3)
u10 = Usuario(310, "Juan Pablo Ruiz", 2)

print(u1.mostrar_detalle())
print(u2.mostrar_detalle())
print(u3.mostrar_detalle())
print(u4.mostrar_detalle())
print(u5.mostrar_detalle())
print(u6.mostrar_detalle())
print(u7.mostrar_detalle())
print(u8.mostrar_detalle())
print(u9.mostrar_detalle())
print(u10.mostrar_detalle())


print("________________DANDO DE ALTA BIBLIOTECARIOS________________")


b1 = Bibliotecario(401, "Patricia Medina")
b2 = Bibliotecario(402, "Jorge Vargas")
b3 = Bibliotecario(403, "Elena Morales")
b4 = Bibliotecario(404, "Francisco Rios")
b5 = Bibliotecario(405, "Daniela Castro")
b6 = Bibliotecario(406, "Sergio Mendoza")
b7 = Bibliotecario(407, "Monica Ortiz")
b8 = Bibliotecario(408, "Ricardo Silva")
b9 = Bibliotecario(409, "Andrea Castillo")
b10 = Bibliotecario(410, "Hugo Navarro")

print(b1.mostrar_detalle())
print(b2.mostrar_detalle())
print(b3.mostrar_detalle())
print(b4.mostrar_detalle())
print(b5.mostrar_detalle())
print(b6.mostrar_detalle())
print(b7.mostrar_detalle())
print(b8.mostrar_detalle())
print(b9.mostrar_detalle())
print(b10.mostrar_detalle())


print("________________VALIDACIÓN DE DATOS FINALIZADA________________")



print("________________INICIANDO PROCESO DE PRÉSTAMO________________")


sucursal_puebla = Sucursal(1, "Biblioteca Central Puebla")

print(f"Sucursal Activa: {sucursal_puebla.nombre}")
print(f"Bibliotecario en turno: {b1.nombre}")
print(f"Usuario: {u1.nombre} (Límite: {u1.limitePrestamos} materiales)")

print("\n[SISTEMA]: Solicitando préstamos...")
print(b1.gestionarPrestamo(u1, L1, "2026-03-01", "2026-03-15"))
print(b1.gestionarPrestamo(u1, L3, "2026-03-01", "2026-03-15"))

print("\n[SISTEMA]: Validando disponibilidad de inventario físico...")
print(f"¿El libro '{L1.titulo}' sigue en el estante?: {L1.disponible}")


print("________________SIMULANDO RETRASO EN DEVOLUCIÓN________________")

multa = Penalizacion(0.0, "Retraso de 3 días en entrega", False)
print(multa.calcularMulta(3))
print(f"[ALERTA ESTADO]: {multa.bloquearUsuario()}")

print(f"\nResumen de Cuenta de {u1.nombre}:")
print(f"Materiales Activos: {len(u1.listaActiva)}")
print(f"Adeudo Pendiente: ${multa.monto}")
print("Estado: BLOQUEADO. Ticket generado en PDF.")