# SPDX-License-Identifier: Apache-2.0
"""Work out the example on the match-to-rating page with OPEN's rating engine.

The players and matches are made up. Three of the players earn their ratings in
league matches first, because the engine takes no hand-set rating for a player
who is not new. The numbers are not OPEN ratings.

Run it with ``uv run python scripts/worked_example.py``. It prints the figures
that are on the page, and ``tests/test_worked_example.py`` compares the two.
"""

from dataclasses import dataclass
from datetime import date, timedelta
from statistics import fmean

import open_engine
from open_engine import (
    Config,
    Match,
    MatchType,
    PlayerUpdate,
    RatingFormat,
    replay_with_updates,
)

PARAMETER_SET = "v2"

ANA = "P-7K3M-QX9H"
BEN = "P-4TNW-2R8N"
CLEO = "P-2ZC8-VJ5M"
DEV = "P-9HDQ-6MA2"
NAMES = {ANA: "Ana", BEN: "Ben", CLEO: "Cleo", DEV: "Dev"}

# These players only fill the other places, so they have no OPEN Code.
X, Y, Z = "fill-in x", "fill-in y", "fill-in z"

type Team = tuple[str, str]
type Score = tuple[int, int]

LEAGUE_START = date(2026, 9, 5)
LEAGUE_ROUNDS = 2
LEAGUE_ROUND: list[tuple[Team, Team, Score]] = [
    ((BEN, X), (CLEO, Y), (7, 11)),
    ((BEN, CLEO), (DEV, X), (11, 6)),
    ((CLEO, DEV), (BEN, Y), (11, 3)),
    ((CLEO, Z), (DEV, X), (11, 9)),
    ((BEN, DEV), (Y, Z), (11, 5)),
    ((CLEO, X), (BEN, DEV), (11, 9)),
    ((DEV, Y), (BEN, Z), (11, 9)),
    ((CLEO, Y), (X, Z), (11, 8)),
]

EXAMPLE_DATE = date(2026, 12, 26)
LOSERS: Team = (ANA, BEN)
WINNERS: Team = (CLEO, DEV)
SCORE: Score = (9, 11)


@dataclass(frozen=True)
class ExamplePlayer:
    """One player, with their rating before and after the example match."""

    name: str
    open_code: str
    matches_before: int
    before: float
    change: float
    after: float


@dataclass(frozen=True)
class Example:
    """The example match. The score and the shares are the losing team's first."""

    players: tuple[ExamplePlayer, ...]
    score: Score
    losers_rating: float
    winners_rating: float
    expected_share: float
    actual_share: float
    engine_version: str
    parameter_set: str


def doubles_match(
    match_id: str,
    teams: tuple[Team, Team],
    score: Score,
    played_on: date,
    match_type: MatchType,
) -> Match:
    """One game of side-out scoring to 11, which is the engine's default."""
    return Match(
        match_id=match_id,
        team_a=teams[0],
        team_b=teams[1],
        games=(score,),
        played_on=played_on,
        rating_format=RatingFormat.DOUBLES,
        match_type=match_type,
        best_of=1,
    )


def league_matches() -> list[Match]:
    """The matches in which Ben, Cleo, and Dev earn their ratings, one a week."""
    return [
        doubles_match(
            f"league-{week + 1}",
            (team_a, team_b),
            score,
            LEAGUE_START + timedelta(weeks=week),
            MatchType.LEAGUE,
        )
        for week, (team_a, team_b, score) in enumerate(LEAGUE_ROUND * LEAGUE_ROUNDS)
    ]


def work_out() -> Example:
    """Replay every match with the engine and report what the last one did."""
    example_match = doubles_match(
        "example", (LOSERS, WINNERS), SCORE, EXAMPLE_DATE, MatchType.TOURNAMENT
    )
    ledger = [*league_matches(), example_match]
    config = Config.published(PARAMETER_SET)
    update = replay_with_updates(ledger, cfg=config, as_of=EXAMPLE_DATE).updates[-1]

    def example_player(player: PlayerUpdate) -> ExamplePlayer:
        code = player.player_id
        return ExamplePlayer(
            name=NAMES[code],
            open_code=code,
            matches_before=sum(
                code in (*match.team_a, *match.team_b) for match in ledger[:-1]
            ),
            before=player.rating_before,
            change=player.delta,
            after=player.rating_after,
        )

    return Example(
        players=tuple(example_player(p) for p in (*update.team_a, *update.team_b)),
        score=SCORE,
        losers_rating=fmean(player.rating_before for player in update.team_a),
        winners_rating=fmean(player.rating_before for player in update.team_b),
        expected_share=update.expected_a,
        actual_share=update.actual_a,
        engine_version=open_engine.__version__,
        parameter_set=PARAMETER_SET,
    )


def main() -> None:
    example = work_out()
    lost, won = example.score
    total = lost + won
    print("Made-up players and matches. These are not OPEN ratings.")
    print(
        f"Engine {example.engine_version}, parameter set {example.parameter_set}. "
        f"Ana and Ben lose to Cleo and Dev, {lost}-{won}."
    )
    print(
        f"Team ratings: Ana and Ben {example.losers_rating:.2f}, "
        f"Cleo and Dev {example.winners_rating:.2f}"
    )
    print(
        f"Ana and Ben's expected share: {example.expected_share:.0%}, "
        f"about {example.expected_share * total:.0f} of {total} points"
    )
    print(
        f"Ana and Ben's actual share: {example.actual_share:.0%}, "
        f"{lost} of {total} points"
    )
    print()
    print(f"{'Player':<8}{'OPEN Code':<13}{'Before':>6}{'Change':>8}{'After':>7}")
    for player in example.players:
        print(
            f"{player.name:<8}{player.open_code:<13}{player.before:>6.2f}"
            f"{player.change:>+8.2f}{player.after:>7.2f}"
        )


if __name__ == "__main__":
    main()
