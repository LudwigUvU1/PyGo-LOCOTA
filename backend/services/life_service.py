from datetime import datetime


class LifeService:

    MAX_LIVES = 5
    RECOVERY_MINUTES = 10

    @staticmethod
    def recover_lives(user):

        current_lives = user["lives"]

        if current_lives >= LifeService.MAX_LIVES:
            return current_lives

        last_update = datetime.fromisoformat(
            user["last_life_update"]
        )

        now = datetime.now()

        minutes_passed = (
            now - last_update
        ).total_seconds() / 60

        recovered_lives = int(
            minutes_passed //
            LifeService.RECOVERY_MINUTES
        )

        if recovered_lives <= 0:
            return current_lives

        new_lives = min(
            current_lives + recovered_lives,
            LifeService.MAX_LIVES
        )

        return new_lives