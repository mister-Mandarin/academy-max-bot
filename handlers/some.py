from maxapi import Bot, Dispatcher, F
from maxapi.types import MessageCreated

from maxapi import Router, F

dp = Router()


@dp.message_created(F.message.body.text == 'привет')
async def on_hello(event: MessageCreated):
    await event.message.answer('Привет!')


@dp.message_created(F.message.body.text.len() > 0)
async def on_non_empty(event: MessageCreated):
    await event.message.answer('Я не обрабатываю текстовые сообщения. Пожалуйста воспользуйтесь командой /start')
