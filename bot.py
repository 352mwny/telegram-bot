if msg.audio:
    file_id = msg.audio.file_id
    media_type = "audio"
elif msg.voice:
    file_id = msg.voice.file_id
    media_type = "voice"
elif msg.video:
    file_id = msg.video.file_id
    media_type = "video"
elif msg.document:
    file_id = msg.document.file_id
    media_type = "document"
elif msg.photo:
    file_id = msg.photo[-1].file_id
    media_type = "photo"

if file_id:
    vault.append({"file_id": file_id, "type": media_type, "caption": caption})
    save_vault()
    await msg.reply_text(f"Locked in: saved as '{caption}'")
matches = [item for item in vault if query in item["caption"].lower()]
if not matches:
    await update.message.reply_text(f"Nothing found for '{query}'")
    return

for item in matches:
    f_id = item["file_id"]
    cap = item["caption"]
    m_type = item["type"]
    if m_type == "audio":
        await update.message.reply_audio(audio=f_id, caption=cap)
    elif m_type == "video":
        await update.message.reply_video(video=f_id, caption=cap)
    elif m_type == "photo":
        await update.message.reply_photo(photo=f_id, caption=cap)
    elif m_type == "voice":
        await update.message.reply_voice(voice=f_id, caption=cap)
    else:
        await update.message.reply_document(document=f_id, caption=cap)
