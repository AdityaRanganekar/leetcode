-- 550. Game Play Analysis IV
-- Difficulty: Medium
-- https://leetcode.com/problems/game-play-analysis-iv/
-- Runtime: 472 ms | Memory: 0B

with FirstLogins as (
    select
    player_id,
    min(event_date) as firstlogindate
    from Activity 
    group by player_id
)
Select
round(count(a.player_id)*1.0/(Select count (Distinct(player_id)) from Activity), 2)
as fraction
from FirstLogins f
left join Activity a
on f.player_id = a.player_id
and a.event_date = f.firstlogindate+ Interval '1 Day';
