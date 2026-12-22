# Write your MySQL query statement below
with cte as(
    select user_id from course_completions
    group by user_id
    having count(*) >= 5
    and avg(course_rating) >= 4
),
cte2 as(
    select course_name as first_course,
    lead(course_name) over(partition by user_id order by completion_date) as second_course
    from course_completions
    where user_id in (select user_id from cte)
)
select  first_course,
        second_course,
        count(*) as transition_count
        from cte2
        group by first_course,second_course
        having second_course is not null
        order by transition_count desc,
                 first_course asc,
                 second_course asc;