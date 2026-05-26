"""
Database Manager for the AAC Application.
Handles SQLite creation, schema initialization, default data seeding, and queries.
"""
import sqlite3
import os
import logging
from config.settings import DB_PATH

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("DatabaseManager")

class DatabaseManager:
    def __init__(self, db_path=DB_PATH):
        self.db_path = db_path
        self.initialize_database()

    def get_connection(self):
        """Returns a sqlite3 connection object."""
        return sqlite3.connect(self.db_path)

    def initialize_database(self):
        """Creates tables if they don't exist and seeds initial data."""
        connection = self.get_connection()
        cursor = connection.cursor()

        # Enable foreign keys
        cursor.execute("PRAGMA foreign_keys = ON;")

        # Create Categories table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS categories (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL UNIQUE,
                icon_path TEXT
            );
        """)

        # Create Items table (pictograms)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                category_id INTEGER NOT NULL,
                name TEXT NOT NULL,
                phrase TEXT NOT NULL,
                image_path TEXT NOT NULL,
                usage_count INTEGER DEFAULT 0,
                FOREIGN KEY (category_id) REFERENCES categories (id) ON DELETE CASCADE
            );
        """)

        connection.commit()

        # Seed categories if table is empty
        cursor.execute("SELECT COUNT(*) FROM categories;")
        if cursor.fetchone()[0] == 0:
            logger.info("Seeding database with default categories and items...")
            self._seed_default_data(cursor)
            connection.commit()

        connection.close()

    def _seed_default_data(self, cursor):
        """Seeds the database with default AAC elements."""
        # 1. Default Categories
        categories_data = [
            ("Emociones", "cat_emociones.png"),
            ("Alimentación", "cat_alimentacion.png"),
            ("Necesidades", "cat_necesidades.png"),
            ("Actividades", "cat_actividades.png"),
            ("Familia", "cat_familia.png"),
            ("Dolor", "cat_dolor.png"),
            ("Rutinas", "cat_rutinas.png")
        ]

        cursor.executemany(
            "INSERT INTO categories (name, icon_path) VALUES (?, ?);",
            categories_data
        )

        # Retrieve mapped category IDs
        cursor.execute("SELECT name, id FROM categories;")
        category_ids = {name: cat_id for name, cat_id in cursor.fetchall()}

        # 2. Default Items (Pictograms + Phrases)
        items_data = [
            # Category: Emociones
            (category_ids["Emociones"], "Feliz", "Estoy feliz", "emo_feliz.png"),
            (category_ids["Emociones"], "Triste", "Estoy triste", "emo_triste.png"),
            (category_ids["Emociones"], "Enojado", "Estoy enojado", "emo_enojado.png"),
            (category_ids["Emociones"], "Cansado", "Estoy cansado", "emo_cansado.png"),
            (category_ids["Emociones"], "Asustado", "Tengo miedo", "emo_asustado.png"),

            # Category: Alimentación
            (category_ids["Alimentación"], "Agua", "Quiero agua", "ali_agua.png"),
            (category_ids["Alimentación"], "Comida", "Tengo hambre", "ali_comida.png"),
            (category_ids["Alimentación"], "Fruta", "Quiero comer fruta", "ali_fruta.png"),
            (category_ids["Alimentación"], "Leche", "Quiero leche", "ali_leche.png"),
            (category_ids["Alimentación"], "Pan", "Quiero pan", "ali_pan.png"),

            # Category: Necesidades
            (category_ids["Necesidades"], "Baño", "Quiero ir al baño", "nec_banio.png"),
            (category_ids["Necesidades"], "Ayuda", "Necesito ayuda", "nec_ayuda.png"),
            (category_ids["Necesidades"], "Dormir", "Quiero dormir", "nec_dormir.png"),
            (category_ids["Necesidades"], "Vestirse", "Quiero vestirme", "nec_vestirse.png"),

            # Category: Actividades
            (category_ids["Actividades"], "Jugar", "Quiero jugar", "act_jugar.png"),
            (category_ids["Actividades"], "Leer", "Quiero leer un libro", "act_leer.png"),
            (category_ids["Actividades"], "Música", "Quiero escuchar música", "act_musica.png"),
            (category_ids["Actividades"], "Pasear", "Quiero salir a pasear", "act_pasear.png"),

            # Category: Familia
            (category_ids["Familia"], "Mamá", "Quiero ver a mamá", "fam_mama.png"),
            (category_ids["Familia"], "Papá", "Quiero ver a papá", "fam_papa.png"),
            (category_ids["Familia"], "Hermano/a", "Quiero ver a mi hermano/a", "fam_hermano.png"),
            (category_ids["Familia"], "Abuelo/a", "Quiero ver a mis abuelos", "fam_abuelos.png"),

            # Category: Dolor
            (category_ids["Dolor"], "Cabeza", "Me duele la cabeza", "dol_cabeza.png"),
            (category_ids["Dolor"], "Estómago", "Me duele el estómago", "dol_estomago.png"),
            (category_ids["Dolor"], "Dientes", "Me duelen los dientes", "dol_dientes.png"),
            (category_ids["Dolor"], "Herida", "Me lastimé y me duele", "dol_herida.png"),

            # Category: Rutinas
            (category_ids["Rutinas"], "Dientes", "Voy a cepillarme los dientes", "rut_dientes.png"),
            (category_ids["Rutinas"], "Bañarse", "Me voy a bañar", "rut_banio.png"),
            (category_ids["Rutinas"], "Despertar", "Buenos días", "rut_despertar.png"),
            (category_ids["Rutinas"], "Acostarse", "Buenas noches", "rut_acostarse.png"),
        ]

        cursor.executemany(
            "INSERT INTO items (category_id, name, phrase, image_path) VALUES (?, ?, ?, ?);",
            items_data
        )
        logger.info(f"Database successfully seeded with {len(items_data)} communication cards.")

    # --- Queries ---

    def get_all_categories(self):
        """Returns all categories in the database."""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, name, icon_path FROM categories ORDER BY id;")
        rows = cursor.fetchall()
        conn.close()
        
        categories = []
        for r in rows:
            categories.append({
                "id": r[0],
                "name": r[1],
                "icon_path": r[2]
            })
        return categories

    def get_items_by_category(self, category_id):
        """Returns all communication cards belonging to a category, sorted by usage frequency descending then by name."""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT id, category_id, name, phrase, image_path, usage_count FROM items WHERE category_id = ? ORDER BY usage_count DESC, name ASC;",
            (category_id,)
        )
        rows = cursor.fetchall()
        conn.close()

        items = []
        for r in rows:
            items.append({
                "id": r[0],
                "category_id": r[1],
                "name": r[2],
                "phrase": r[3],
                "image_path": r[4],
                "usage_count": r[5]
            })
        return items

    def increment_usage(self, item_id):
        """Increments the frequency of use of a communication card."""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE items SET usage_count = usage_count + 1 WHERE id = ?;",
            (item_id,)
        )
        conn.commit()
        conn.close()
        logger.info(f"Incremented usage count for item_id: {item_id}")

    def add_new_item(self, category_id, name, phrase, image_path):
        """Interface to dynamically add a new communication item."""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO items (category_id, name, phrase, image_path) VALUES (?, ?, ?, ?);",
            (category_id, name, phrase, image_path)
        )
        conn.commit()
        new_id = cursor.lastrowid
        conn.close()
        logger.info(f"Added new item '{name}' with id: {new_id}")
        return new_id
