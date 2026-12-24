SELECT design,
       COUNT(*) AS trials,
       SUM(completed) AS completed_trials,
       ROUND(100.0 * AVG(completed), 1) AS completion_pct,
       ROUND(AVG(speed), 3) AS mean_speed_m_s,
       ROUND(MAX(speed) - MIN(speed), 3) AS speed_range_m_s
FROM trials
GROUP BY design
ORDER BY completion_pct DESC, mean_speed_m_s DESC;
