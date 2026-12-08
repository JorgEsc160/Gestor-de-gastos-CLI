# Gestor de Gastos CLI

[Español](#español) | [English](#english)

---

## Español

Aplicación de terminal para registrar y consultar ingresos y gastos personales. Los datos se guardan en una base de datos MySQL.

### Funcionalidades

- Agregar ingresos con monto y categoría.
- Agregar gastos con monto y categoría.
- Listar todos los ingresos.
- Listar todos los gastos.
- Persistencia en MySQL con consultas parametrizadas.

### Tecnologías

- Python 3.10 o superior (usa `match`)
- MySQL 8
- mysql-connector-python

### Estructura del proyecto

```
.
├── main.py         # Punto de entrada y bucle del menú
├── utils.py        # Lógica del menú (decide qué función ejecutar)
├── funciones.py    # Operaciones de ingresos y gastos (entrada y salida por consola)
├── storage.py      # Conexión y consultas a MySQL
├── schema.sql      # Creación de la base de datos y las tablas
└── .gitignore
```

### Instalación

1. Clona el repositorio:

   ```bash
   git clone https://github.com/JorgEsc160/Gestor-de-gastos-CLI.git
   cd Gestor-de-gastos-CLI
   ```

2. Instala la dependencia:

   ```bash
   pip install mysql-connector-python
   ```

3. Crea la base de datos y las tablas. Desde MySQL Workbench abre `schema.sql` y ejecútalo, o desde la terminal:

   ```bash
   mysql -u root -p < schema.sql
   ```

4. Configura tus credenciales en la función `conectar()` de `storage.py`:

   ```python
   mysql.connector.connect(
       host="localhost",
       user="root",
       password="tu_contraseña",
       database="gestor_gastos"
   )
   ```

  

### Uso

```bash
python main.py
```

```
![Menú del gestor de gastos](docs/menu.png)
```

### Modelo de datos

Las tablas `ingresos` y `gastos` tienen la misma estructura:

| Columna   | Tipo          | Descripción                    |
|-----------|---------------|--------------------------------|
| id        | INT (PK, AI)  | Identificador del registro     |
| monto     | DECIMAL(12,2) | Valor del movimiento           |
| categoria | VARCHAR(100)  | Categoría (arriendo, comida…)  |
| fecha     | TIMESTAMP     | Fecha de registro automática   |

### Próximos pasos

- Balance total y resumen por categoría.
- Editar y eliminar registros.
- Validación de entradas.
- Filtros por fecha y categoría.
- Credenciales mediante variables de entorno.
- Exportar a CSV.

---

## English

Terminal application to record and query personal income and expenses. Data is stored in a MySQL database.

### Features

- Add income with amount and category.
- Add expenses with amount and category.
- List all income records.
- List all expense records.
- MySQL persistence using parameterized queries.

### Tech stack

- Python 3.10 or higher (uses `match`)
- MySQL 8
- mysql-connector-python

### Project structure

```
.
├── main.py         # Entry point and menu loop
├── utils.py        # Menu logic (decides which function to run)
├── funciones.py    # Income and expense operations (console input and output)
├── storage.py      # MySQL connection and queries
├── schema.sql      # Database and table creation
└── .gitignore
```

### Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/JorgEsc160/Gestor-de-gastos-CLI.git
   cd Gestor-de-gastos-CLI
   ```

2. Install the dependency:

   ```bash
   pip install mysql-connector-python
   ```

3. Create the database and tables. In MySQL Workbench open `schema.sql` and run it, or from the terminal:

   ```bash
   mysql -u root -p < schema.sql
   ```

4. Set your credentials in the `conectar()` function in `storage.py`:

   ```python
   mysql.connector.connect(
       host="localhost",
       user="root",
       password="your_password",
       database="gestor_gastos"
   )
   ```

   Do not commit your real password to the repository.

### Usage

```bash
python main.py
```

The program shows a menu with five options: add income, add expense, list income, list expenses, and exit.

### Data model

The `ingresos` (income) and `gastos` (expenses) tables share the same structure:

| Column    | Type          | Description                     |
|-----------|---------------|---------------------------------|
| id        | INT (PK, AI)  | Record identifier               |
| monto     | DECIMAL(12,2) | Amount                          |
| categoria | VARCHAR(100)  | Category (rent, food, etc.)     |
| fecha     | TIMESTAMP     | Automatic creation timestamp    |

### Roadmap

- Total balance and summary by category.
- Edit and delete records.
- Input validation.
- Filters by date and category.
- Credentials via environment variables.
- CSV export.