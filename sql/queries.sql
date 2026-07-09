-- ============================================================
-- Sports Analytics Queries
-- ============================================================

-- 1. Top 10 scorers overall
SELECT
    p.name,
    p.team,
    p.position,
    SUM(ps.points)  AS total_points,
    AVG(ps.points)  AS avg_points
FROM player_stats ps
JOIN players p ON ps.player_id = p.player_id
GROUP BY p.name, p.team, p.position
ORDER BY total_points DESC
LIMIT 10;

-- 2. Team win rate by season
SELECT
    home_team AS team,
    season,
    COUNT(*) AS games_played,
    SUM(CASE WHEN home_score > away_score THEN 1 ELSE 0 END) AS wins,
    ROUND(
        SUM(CASE WHEN home_score > away_score THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2
    ) AS win_rate_pct
FROM games
GROUP BY home_team, season
ORDER BY season, win_rate_pct DESC;

-- 3. Home vs Away performance
SELECT
    'Home' AS venue,
    AVG(home_score) AS avg_score,
    SUM(CASE WHEN home_score > away_score THEN 1 ELSE 0 END) * 100.0 / COUNT(*) AS win_pct
FROM games
UNION ALL
SELECT
    'Away',
    AVG(away_score),
    SUM(CASE WHEN away_score > home_score THEN 1 ELSE 0 END) * 100.0 / COUNT(*)
FROM games;

-- 4. Minutes played vs points scored
SELECT
    p.name,
    AVG(ps.minutes) AS avg_minutes,
    AVG(ps.points)  AS avg_points
FROM player_stats ps
JOIN players p ON ps.player_id = p.player_id
GROUP BY p.name
HAVING AVG(ps.minutes) > 10
ORDER BY avg_minutes DESC;
