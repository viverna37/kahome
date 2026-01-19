from dataclasses import dataclass
from environs import Env


@dataclass
class TgBot:
    token: str
    admin_ids: list[int]



@dataclass
class DbConfig:
    host: str
    password: str
    user: str
    database: str
    port: int

    @property
    def url(self) -> str:
        """Генерирует URL для SQLAlchemy"""
        return f"postgresql+asyncpg://{self.user}:{self.password}@{self.host}:{self.port}/{self.database}"

@dataclass
class Config:
    tg_bot: TgBot
    db: DbConfig

def load_config(path: str = None) -> Config:
    env = Env()
    env.read_env(path)
    print(env.str("USER_DB"))
    return Config(
        tg_bot=TgBot(
            token=env.str("BOT_TOKEN"),
            admin_ids=list(map(int, env.list("ADMIN_IDS")))
        ),
        db=DbConfig(
            host=env.str("HOST"),
            password=env.str("PASSWORD"),
            user=env.str("USER_DB"),
            database=env.str("DATABASE"),
            port=env.int("PORT")
        )
    )
