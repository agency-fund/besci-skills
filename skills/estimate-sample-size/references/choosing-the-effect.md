# Choosing the change to plan on without published studies

How to help a team that has no effect size and no studies to draw one from set the change to plan on, so the calculation starts from a number the team believes.

Ask the three questions in order, one at a time, offering your suggested answer each time. Record the result in the inputs table as "the team's judgment", with the reasons the team gave. Confirm the number with the team before running the script.

## 1. Is it worth acting on?

"If this change held for everyone you would reach at scale, how many more people would do it? Is that worth the effort and cost of building and running the new version?"

Pass `--reach` with the number reached at scale, and the script states the change as people: at 80,000 people a year, 2 more in 100 is about 1,600 more people. The answer is a decision about cost and value, not a forecast. J-PAL's guides describe it as the smallest effect that would still make the program worthwhile for the partner (Gupta and Kopper 2021; Doyle and Feeney 2021). BIT adds that a 2-point gain from a free or cheap letter is "still a meaningful improvement", especially at scale (Kettle and Persian 2022, Box 1.3).

## 2. Is it realistic?

"In BIT's experience, communication interventions often don't bring about a change that is larger than 2-3 percentage points" (Kettle and Persian 2022, Box 1.3, which adds that there are many exceptions). A new wording, layout, or reminder is a communication change. Bigger changes to the choice itself, such as removing steps, changing a default, or adding an incentive, can do more, but no source in this skill gives a figure for them: say the number is the team's judgment. Results from the team's own past tests with the same people are the best guide when they exist.

## 3. How big is it next to the baseline?

Put the change beside the rate it starts from. Two points on a 40% baseline is a 5% rise; two points on a 2% baseline doubles the rate, which few changes do. Ask whether anything the team has tried has moved this outcome that much, in their own data or past tests.

## When the answers disagree

If the change worth acting on is larger than what is realistic, say so: the test could confirm only a change the team is unlikely to get. The choice then is a bolder version or not testing yet, never a larger planned change. If the team turns out to have published estimates after all, `estimate-expected-effect` turns them into a change to plan on.
