from aiogram import Router, F
from aiogram.types import CallbackQuery
from loguru import logger

from cute_tablet_bot.service.medicine_service import get_medicine_by_id, delete_medicine
import cute_tablet_bot.bot.keyboards as kb


router = Router()


@router.callback_query(F.data.startswith("delete:"))
async def on_delete_medicine(callback: CallbackQuery):
    med_id = int(callback.data.split(":")[1])
    medicine = await get_medicine_by_id(med_id)

    if medicine.user_id != callback.from_user.id:
        logger.info(
            f"User ID {callback.from_user.id} tried to delete not owned"
            f" med ID {medicine.id}. Owner: ID {medicine.user_id}"
        )
        await callback.answer(
            "⛔ Вы не можете удалять чужие таблетки!", show_alert=True
        )
        return

    await callback.message.edit_text(
        f"Вы действительно хотите удалить {medicine.name} - {medicine.dosage}?",
        reply_markup=kb.delete_confirmation_kb(med_id)
    )

@router.callback_query(F.data.startswith("conf_delete:"))
async def on_conf_delete_medicine(callback: CallbackQuery):
    med_id = int(callback.data.split(":")[1])
    await delete_medicine(med_id)
    logger.debug(f"User ID {callback.from_user.id} deleted med ID {med_id}.")
    await callback.message.edit_text("Таблетка удалена 👌")
