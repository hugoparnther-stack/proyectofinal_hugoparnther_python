# 🏪 Sistema de Gestión de Almacén

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python&logoColor=white)
![Estado](https://img.shields.io/badge/Estado-Completado-brightgreen?style=for-the-badge)
![UPI](https://img.shields.io/badge/Universidad-UPI%20Panamá-red?style=for-the-badge)

> **Proyecto Final** · Programación I · Universidad Politécnica Internacional

---

## 📋 Descripción

Sistema de gestión de almacén desarrollado en Python que permite registrar productos, controlar precios, calcular compras con descuentos automáticos y generar reportes básicos mediante un menú interactivo en consola.

---

## ⚙️ Funcionalidades

| Opción | Función |
|---|---|
| 1️⃣ Agregar producto | Registra nombre, precio unitario y cantidad en stock |
| 2️⃣ Ver inventario | Muestra todos los productos en formato de tabla |
| 3️⃣ Calcular compra | Selecciona productos, calcula subtotales y aplica descuento |
| 4️⃣ Reporte de precios | Muestra el producto más caro, más económico y valor total del inventario |
| 5️⃣ Salir | Cierra el sistema |

---

## 💰 Descuentos automáticos

| Total de compra | Descuento |
|---|---|
| $100 – $199 | 5% |
| $200 – $499 | 10% |
| $500 o más | 15% |

---

## 🧠 Conceptos aplicados

```
✔ Variables y listas
✔ Entrada de datos con input()
✔ Ciclo while (menú principal y validaciones)
✔ Ciclo for (recorrido de productos)
✔ Estructuras if, elif, else
✔ Operadores aritméticos y lógicos
✔ Sentencias break y continue
✔ Funciones definidas con def
✔ Código completamente documentado
```

---

## ▶️ Ejemplo de ejecución

```
==================================================
  SISTEMA DE GESTIÓN DE ALMACÉN
==================================================
  Bienvenido al sistema de control de inventario.

--------------------------------------------------
  MENÚ PRINCIPAL
--------------------------------------------------
  1. Agregar producto
  2. Ver inventario
  3. Calcular compra
  4. Reporte de precios
  5. Salir
--------------------------------------------------
  Seleccione una opción: 1

  AGREGAR PRODUCTO
  Nombre del producto: Arroz
  Precio unitario ($): 1.50
  Cantidad en stock: 100
  ✔  Producto 'Arroz' registrado correctamente.

  RESUMEN DE COMPRA
  Arroz              5   $  7.50
  Leche             30   $ 67.50
  ----------------------------------------
  Total antes de descuento:    $  75.00
  TOTAL A PAGAR:               $  75.00
  💡 Compras desde $100 obtienen descuentos.
```

---

## 🚀 ¿Cómo ejecutarlo?

**1.** Clona el repositorio:
```bash
git clone https://github.com/hugoparnther-stack/proyectofinal_hugoparnther_python.git
```

**2.** Entra a la carpeta:
```bash
cd proyectofinal_hugoparnther_python
```

**3.** Ejecuta el programa:
```bash
python Proyectofinal_hugoparnther.py
```

---

## 👤 Autor

**Hugo Parnther**  
Estudiante de Programación · Universidad Politécnica Internacional

---

<p align="center">Hecho con 🐍 Python</p>
