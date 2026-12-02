from database.db import engine, get_sql
from logger import logger


def migrate():
    migration_name = 'add_news_code'
    logger.info(f'Начало миграции: {migration_name}')
    with engine.begin() as connection:
        connection.execute(get_sql(migration_name))
    logger.info(f'Миграция успешно завершена: {migration_name}')


if __name__ == '__main__':
    migrate()
