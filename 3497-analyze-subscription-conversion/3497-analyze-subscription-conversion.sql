# Write your MySQL query statement below
with cte as (
    select user_id from UserActivity
    group by user_id
    having count(case when activity_type='paid' then 1 end) > 0
    and count(case when activity_type='free_trial' then 1 end) > 0
)
select c.user_id,
        round(
            sum(case when ua.activity_type='free_trial'then ua.activity_duration end)/
            count(case when ua.activity_type='free_trial'then 'free_trial' end)
            ,2
        )as trial_avg_duration,
        round(
            sum(case when ua.activity_type='paid'then ua.activity_duration end)/
            count(case when ua.activity_type='paid'then 'paid' end)
            ,2
        )as paid_avg_duration
from UserActivity ua
join cte c on
ua.user_id = c.user_id
group by ua.user_id;