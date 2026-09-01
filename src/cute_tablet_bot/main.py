import asyncio

from cute_tablet_bot.bot.instance import bot, scheduler, dp

from cute_tablet_bot.config import settings as config
from cute_tablet_bot.config import CHECK_REMINDERS_INTERVAL_SECS as CHECK_INTERVAL
from cute_tablet_bot.bot.handlers import router
from cute_tablet_bot.scheduler.jobs import check_reminders, reset_snoozed_today

BOT_TOKEN = config.bot_token


async def main() -> None:
    dp.include_router(router)

    scheduler.add_job(
        check_reminders,
        "interval",
        seconds=CHECK_INTERVAL,
        args=[bot],
    )

    scheduler.add_job(
        reset_snoozed_today,
        trigger="cron",
        hour=0,
        minute=0,
    )

    scheduler.start()

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
