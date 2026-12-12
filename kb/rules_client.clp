(defrule ask-client-close-deal
    (answer (question companion) (value client))
    (not (answer (question client-close-deal)))
    =>
    (assert (ui-state
        (type question)
        (id client-close-deal)
        (answers yes no))))

(defrule ask-client-expense-account
    (answer (question companion) (value client))
    (answer (question client-close-deal) (value yes))
    (not (answer (question client-expense-account)))
    =>
    (assert (ui-state
        (type question)
        (id client-expense-account)
        (answers yes no))))

(defrule ask-client-dinner-after
    (answer (question companion) (value client))
    (answer (question client-expense-account) (value yes))
    (not (answer (question client-dinner-after)))
    =>
    (assert (ui-state
        (type question)
        (id client-dinner-after)
        (answers yes no))))

(defrule ask-client-schmoozing
    (answer (question companion) (value client))
    (answer (question client-close-deal) (value no))
    (not (answer (question shared-schmoozing)))
    =>
    (assert (ui-state
        (type question)
        (id shared-schmoozing)
        (answers yes no))))

(defrule ask-client-have-a-life
    (answer (question companion) (value client))
    (answer (question shared-schmoozing) (value no))
    (not (answer (question shared-have-a-life)))
    =>
    (assert (ui-state
        (type question)
        (id shared-have-a-life)
        (answers yes no))))

(defrule ask-client-big-drinker
    (answer (question companion) (value client))
    (answer (question shared-schmoozing) (value yes))
    (not (answer (question shared-big-drinker)))
    =>
    (assert (ui-state
        (type question)
        (id shared-big-drinker)
        (answers yes no))))

(defrule ask-client-obligated-keep-up
    (answer (question companion) (value client))
    (answer (question shared-big-drinker) (value yes))
    (not (answer (question shared-obligated-keep-up)))
    =>
    (assert (ui-state
        (type question)
        (id shared-obligated-keep-up)
        (answers yes no))))

(defrule ask-client-mormon
    (answer (question companion) (value client))
    (answer (question shared-big-drinker) (value no))
    (not (answer (question shared-mormon)))
    =>
    (assert (ui-state
        (type question)
        (id shared-mormon)
        (answers yes no))))

(defrule conclude-client-fancy-cocktail
    (answer (question companion) (value client))
    (or (answer (question client-expense-account) (value no))
        (answer (question shared-obligated-keep-up) (value no)))
    =>
    (assert (ui-state
        (type conclusion)
        (id fancy-cocktail))))

(defrule conclude-client-martini
    (answer (question companion) (value client))
    (answer (question client-dinner-after) (value yes))
    =>
    (assert (ui-state
        (type conclusion)
        (id martini))))

(defrule conclude-client-wine
    (answer (question companion) (value client))
    (or (answer (question client-dinner-after) (value no))
        (answer (question shared-mormon) (value no)))
    =>
    (assert (ui-state
        (type conclusion)
        (id wine))))

(defrule conclude-client-highball
    (answer (question companion) (value client))
    (answer (question shared-obligated-keep-up) (value yes))
    =>
    (assert (ui-state
        (type conclusion)
        (id highball))))

(defrule conclude-client-non-alcoholic
    (answer (question companion) (value client))
    (answer (question shared-mormon) (value yes))
    =>
    (assert (ui-state
        (type conclusion)
        (id non-alcoholic))))

(defrule conclude-client-stop-get-a-life
    (answer (question companion) (value client))
    (answer (question shared-have-a-life) (value no))
    =>
    (assert (ui-state
        (type stop)
        (id stop-get-a-life))))

(defrule retry-client-not-honest
    (answer (question companion) (value client))
    (answer (question shared-have-a-life) (value yes))
    =>
    (assert (ui-state
        (type retry)
        (id retry-not-honest))))