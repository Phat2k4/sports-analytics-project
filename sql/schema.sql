-- Sports Analytics Database Schema

CREATE TABLE players (
    player_id   INT PRIMARY KEY,
    name        VARCHAR(100) NOT NULL,
    team        VARCHAR(50),
    position    VARCHAR(10),
    age         INT
);

CREATE TABLE games (
    game_id     INT PRIMARY KEY,
    date        DATE NOT NULL,
    home_team   VARCHAR(50),
    away_team   VARCHAR(50),
    home_score  INT,
    away_score  INT,
    season      VARCHAR(10)
);

CREATE TABLE player_stats (
    stat_id     INT PRIMARY KEY,
    player_id   INT REFERENCES players(player_id),
    game_id     INT REFERENCES games(game_id),
    points      INT,
    assists     INT,
    rebounds    INT,
    minutes     DECIMAL(4,1),
    quarter     INT
);
