(defrule ask-group-official-function
    (answer (question companion) (value group))
    (not (answer (question group-official-function)))
    =>
    (assert (ui-state
        (type question)
        (id group-official-function)
        (answers yes no))))

(defrule ask-group-like-people
    (answer (question companion) (value group))
    (answer (question group-official-function) (value no))
    (not (answer (question group-like-people)))
    =>
    (assert (ui-state
        (type question)
        (id group-like-people)
        (answers no eh))))

(defrule ask-group-write-off
    (answer (question companion) (value group))
    (answer (question group-like-people) (value eh))
    (not (answer (question group-write-off)))
    =>
    (assert (ui-state
        (type question)
        (id group-write-off)
        (answers yes no))))

(defrule ask-group-event-type
    (answer (question companion) (value group))
    (answer (question group-official-function) (value yes))
    (not (answer (question group-event-type)))
    =>
    (assert (ui-state
        (type question)
        (id group-event-type)
        (answers performance-reward holiday-party going-away-party))))

(defrule ask-group-major-celebration
    (answer (question companion) (value group))
    (answer (question group-event-type) (value performance-reward))
    (not (answer (question group-major-celebration)))
    =>
    (assert (ui-state
        (type question)
        (id group-major-celebration)
        (answers yes no))))

(defrule ask-group-get-wasted
    (answer (question companion) (value group))
    (or (answer (question group-event-type) (value holiday-party))
        (answer (question group-major-celebration) (value yes)))
    (not (answer (question group-get-wasted)))
    =>
    (assert (ui-state
        (type question)
        (id group-get-wasted)
        (answers yes no))))

(defrule ask-group-friday-night
    (answer (question companion) (value group))
    (answer (question group-get-wasted) (value yes))
    (not (answer (question group-friday-night)))
    =>
    (assert (ui-state
        (type question)
        (id group-friday-night)
        (answers yes no))))

(defrule ask-group-working-long-time
    (answer (question companion) (value group))
    (answer (question group-friday-night) (value no))
    (not (answer (question group-working-long-time)))
    =>
    (assert (ui-state
        (type question)
        (id group-working-long-time)
        (answers yes no))))

(defrule ask-group-like-person
    (answer (question companion) (value group))
    (answer (question group-event-type) (value going-away-party))
    (not (answer (question group-like-person)))
    =>
    (assert (ui-state
        (type question)
        (id group-like-person)
        (answers yes no))))

(defrule ask-group-schmoozing
    (answer (question companion) (value group))
    (answer (question group-like-person) (value no))
    (not (answer (question shared-schmoozing)))
    =>
    (assert (ui-state
        (type question)
        (id shared-schmoozing)
        (answers yes no))))

(defrule ask-group-have-a-life
    (answer (question companion) (value group))
    (answer (question shared-schmoozing) (value no))
    (not (answer (question shared-have-a-life)))
    =>
    (assert (ui-state
        (type question)
        (id shared-have-a-life)
        (answers yes no))))

(defrule ask-group-big-drinker
    (answer (question companion) (value group))
    (answer (question shared-schmoozing) (value yes))
    (not (answer (question shared-big-drinker)))
    =>
    (assert (ui-state
        (type question)
        (id shared-big-drinker)
        (answers yes no))))

(defrule ask-group-obligated-keep-up
    (answer (question companion) (value group))
    (answer (question shared-big-drinker) (value yes))
    (not (answer (question shared-obligated-keep-up)))
    =>
    (assert (ui-state
        (type question)
        (id shared-obligated-keep-up)
        (answers yes no))))

(defrule ask-group-mormon
    (answer (question companion) (value group))
    (answer (question shared-big-drinker) (value no))
    (not (answer (question shared-mormon)))
    =>
    (assert (ui-state
        (type question)
        (id shared-mormon)
        (answers yes no))))

(defrule conclude-group-fancy-cocktail
    (answer (question companion) (value group))
    (or (answer (question group-like-people) (value no))
        (answer (question shared-obligated-keep-up) (value no)))
    =>
    (assert (ui-state
        (type conclusion)
        (id fancy-cocktail))))

(defrule conclude-group-lowball
    (answer (question companion) (value group))
    (answer (question group-write-off) (value yes))
    =>
    (assert (ui-state
        (type conclusion)
        (id lowball))))

(defrule conclude-group-beer
    (answer (question companion) (value group))
    (answer (question group-write-off) (value no))
    =>
    (assert (ui-state
        (type conclusion)
        (id beer))))

(defrule conclude-group-highball
    (answer (question companion) (value group))
    (or (answer (question group-major-celebration) (value no))
        (answer (question shared-obligated-keep-up) (value yes)))
    =>
    (assert (ui-state
        (type conclusion)
        (id highball))))

(defrule conclude-group-wine
    (answer (question companion) (value group))
    (or (answer (question group-get-wasted) (value no))
        (answer (question shared-mormon) (value no)))
    =>
    (assert (ui-state
        (type conclusion)
        (id wine))))

(defrule conclude-group-martini
    (answer (question companion) (value group))
    (or (answer (question group-friday-night) (value yes))
        (answer (question group-working-long-time) (value no)))
    =>
    (assert (ui-state
        (type conclusion)
        (id martini))))

(defrule conclude-group-bubbly
    (answer (question companion) (value group))
    (or (answer (question group-working-long-time) (value yes))
        (answer (question group-like-person) (value yes)))
    =>
    (assert (ui-state
        (type conclusion)
        (id bubbly))))

(defrule conclude-group-non-alcoholic
    (answer (question companion) (value group))
    (answer (question shared-mormon) (value yes))
    =>
    (assert (ui-state
        (type conclusion)
        (id non-alcoholic))))

(defrule conclude-group-stop-get-a-life
    (answer (question companion) (value group))
    (answer (question shared-have-a-life) (value no))
    =>
    (assert (ui-state
        (type stop)
        (id stop-get-a-life))))

(defrule retry-group-not-honest
    (answer (question companion) (value group))
    (answer (question shared-have-a-life) (value yes))
    =>
    (assert (ui-state
        (type retry)
        (id retry-not-honest))))