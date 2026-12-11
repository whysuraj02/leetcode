# Write your MySQL query statement below
with cte as (
    select student_id,subject,score,exam_date,
            row_number() over(partition by student_id,subject
            order by exam_date asc) as first_rank,
            row_number() over(partition by student_id,subject
            order by exam_date desc) as last_rank
    from Scores
)
select student_id,subject,
max(case when first_rank = 1 then score end) as first_score,
max(case when last_rank = 1 then score end) as latest_score
from cte
group by student_id,subject
having count(*) >= 2
and first_score < latest_score
order by student_id,subject;
