from aiogram.types import CallbackQuery

from cute_tablet_bot.service.medicine_service import get_reminder_with_time
from cute_tablet_bot.bot.keyboards import medicines_actions_kb
from cute_tablet_bot.texts import get_medicine_card_text


async def show_medicine_card(callback: CallbackQuery, med_id: int) -> None:
    med = await get_reminder_with_time(med_id)
    times_str = ", ".join(r for r in med["times"])
    status_str = "Включены ✅" if med["is_active"] else "Отключены ❌"
    snooze_str = "\n\n🔕 Заглушено сегодня" if med["is_snoozed_today"] else ""

    text = get_medicine_card_text(
        name=med["name"],
        dosage=med["dosage"],
        times=times_str,
        status=status_str,
        snooze=snooze_str,
    )

    await callback.message.edit_text(
        text=text,
        reply_markup=medicines_actions_kb(
            med_id, med["is_active"], med["is_snoozed_today"]
        )
    )
