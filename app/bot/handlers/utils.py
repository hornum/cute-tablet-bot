from aiogram.types import CallbackQuery

from app.service.medicine_service import get_reminder_with_time
from app.bot.keyboards import medicines_actions_kb


async def show_medicine_card(callback: CallbackQuery, med_id: int) -> None:
    med = await get_reminder_with_time(med_id)
    times_str = ", ".join(r for r in med["times"])
    status_str = "Включены ✅" if med["is_active"] else "Отключены ❌"
    snooze_str = "\n\n🔕 Заглушено сегодня" if med["is_snoozed_today"] else ""

    await callback.message.edit_text(
        text=f"Что хотите сделать?\n\n"
             f"Название: {med['name']}\n"
             f"Дозировка: {med['dosage']}\n"
             f"Время приёма: {times_str}\n"
             f"Статус напоминаний: {status_str}"
             f"{snooze_str}",
        reply_markup=medicines_actions_kb(med_id, med["is_active"], med["is_snoozed_today"])
    )
