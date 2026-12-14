import logging
from TwitchChannelPointsMiner import TwitchChannelPointsMiner
from TwitchChannelPointsMiner.classes.entities.Streamer import Streamer, StreamerSettings

twitch_miner = TwitchChannelPointsMiner(
    username="waoxie",
    password="", # Zostaw puste, zalogujesz się kodem przy pierwszym starcie
    claim_drops_startup=True,
    priority=[
        Priority.STREAK,
        Priority.DROPS,
        Priority.ORDER
    ],
    logger_settings=LoggerSettings(
        save=False,
        console_level=logging.INFO,
    ),
    streamer_settings=StreamerSettings(
        make_predictions=False, # Zmień na True, jeśli bot ma też obstawiać punkty
        follow_raid=True,
        claim_drops=True,
        watch_streak=True,
    )
)

# Włącza prostą stronę statusu (potrzebne, żeby darmowa chmura nie usypiała bota)
twitch_miner.analytics(host="0.0.0.0", port=10000, refresh=5, days_ago=7)

# Wpisz nicki streamerów (Twitch pozwala zbierać punkty max. na 2 kanałach naraz)
twitch_miner.mine(
    [
        "Qreii",
        "Szzalony",
        "xadrr"
    ],
    followers=False # Zmień na True, jeśli ma zbierać punkty u wszystkich, których obserwujesz
)
