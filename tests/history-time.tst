# Focused temporal vocabulary checks. Context is independently loadable Time.pr.
# Run from Proteus/LocalBuild with -T 3 -t ../../World/tests/history-time.tst:
history/origin, Astronomical origin is a known zero, %History-Origin.history-time//:<READINGS> 0, -, world, public/History/Time.pr
history/era/firstBce, The year before 1 CE is astronomical zero, history-from-bce(1)//:<READINGS> 0, -, world, public/History/Time.pr
history/era/secondBce, BCE conversion crosses zero without a missing year, history-from-bce(2)//:<READINGS> -1, -, world, public/History/Time.pr
history/era/ce, A CE year keeps its astronomical number, history-from-ce(2026)//:<READINGS> 2026, -, world, public/History/Time.pr
history/era/bcAlias, BC shares the BCE conversion, history-from-bc(44)//:<READINGS> -43, -, world, public/History/Time.pr
history/era/adAlias, AD shares the CE conversion, history-from-ad(2026)//:<READINGS> 2026, -, world, public/History/Time.pr
history/era/toBce, Astronomical zero formats as 1 BCE, history-to-bce(0)//:<READINGS> 1, -, world, public/History/Time.pr
history/era/roundTrip, A BCE year survives conversion in both directions, history-to-bce(history-from-bce(44))//:<READINGS> 44, -, world, public/History/Time.pr
history/era/noCivilZero, BCE numbering has no year zero, history-from-bce(0)//:<REJECTED>, -, world, public/History/Time.pr
history/era/wholeYear, An era year label must be a whole year, history-from-ce(3/2)//:<REJECTED>, -, world, public/History/Time.pr
history/era/wrongEra, Positive astronomical years cannot be rendered as BCE, history-to-bce(1)//:<REJECTED>, -, world, public/History/Time.pr
history/era/unknown, An unknown year is not chosen as year one, history-from-bce(_)//:<PARTIAL>, -, world, public/History/Time.pr
history/date/includedBound, An uncertain instant includes both date bounds, history-date(1800\,1850) == 1850//:<READINGS> 1850, -, world, public/History/Time.pr
history/date/outside, A date outside the estimate is incompatible, history-date(1800\,1850) == 1851//:<REJECTED>, -, world, public/History/Time.pr
history/date/conjunction, Independent compatible bounds can establish one date, history-date(1800\,1850) = history-date(1850\,1900)//:<READINGS> 1850, -, world, public/History/Time.pr
history/date/conflict, Disjoint date constraints reject, history-date(1800\,1850) = history-date(1851\,1900)//:<REJECTED>, -, world, public/History/Time.pr
history/date/negativeRadius, Negative uncertainty is invalid, history-about(1800\,-2)//:<REJECTED>, -, world, public/History/Time.pr
history/date/unknown, An unknown bound remains unresolved, history-date(_\,1850)//:<PARTIAL>, -, world, public/History/Time.pr
history/span/startIncluded, An occupied interval includes its first boundary, history-contains(history-span(1800\,1900)\,1800)//:<READINGS> 1800, -, world, public/History/Time.pr
history/span/fraction, A time within an interval needs no whole-year grid, history-contains(history-span(1800\,1900)\,1899.5)//:<READINGS> 3799/2, -, world, public/History/Time.pr
history/span/endExcluded, An occupied interval excludes its final boundary, history-contains(history-span(1800\,1900)\,1900)//:<REJECTED>, -, world, public/History/Time.pr
history/span/empty, A zero-duration interval contains no time, history-contains(history-span(1800\,1800)\,1800)//:<REJECTED>, -, world, public/History/Time.pr
history/span/duration, Duration is endpoint separation rather than date uncertainty, history-duration(history-span(1800\,1900))//:<READINGS> 100, -, world, public/History/Time.pr
history/span/zeroDuration, Coincident endpoints have zero duration, history-duration(history-span(1800\,1800))//:<READINGS> 0, -, world, public/History/Time.pr
history/span/reversed, A reversed occupied interval has no valid duration, history-duration(history-span(1900\,1800))//:<REJECTED>, -, world, public/History/Time.pr
history/span/unknown, Unknown endpoints do not establish a duration, history-duration(history-span(_\,_))//:<PARTIAL>, -, world, public/History/Time.pr
history/age/epoch, An age uses its explicit reference epoch, history-years-before(2000\,11700)//:<READINGS> -9700, -, world, public/History/Time.pr
history/age/negative, Negative years-before is not a past age, history-years-before(2000\,-1)//:<REJECTED>, -, world, public/History/Time.pr
history/period/1800s, The 1800s begin at the start of 1800, %History-1800s.history-span.history-start//:<READINGS> 1800, -, world, public/History/Time.pr
history/period/century, The twentieth century includes year 2000, history-contains(%History-20th-Century.history-span\,2000)//:<READINGS> 2000, -, world, public/History/Time.pr
history/period/centuryEnd, The twentieth century excludes the start of 2001, history-contains(%History-20th-Century.history-span\,2001)//:<REJECTED>, -, world, public/History/Time.pr
history/period/eighties, The 1980s end at the start of 1990, %History-1980s.history-span.history-end//:<READINGS> 1990, -, world, public/History/Time.pr
history/order/overlappingDates, Known order can coexist with overlapping date estimates, {#first=history-instant:{history-time:(history-date(1800\,1850))} #second=history-instant:{history-time:(history-date(1840\,1890))}}\n#order=history-before(%first\,%second)\n(%order.history-earlier@[1].history-time) == 1845//:<READINGS> 1845\n(%order.history-later@[1].history-time) == 1860//:<READINGS> 1860, -, world, public/History/Time.pr
