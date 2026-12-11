(defrule ask-boss-ask-to-drinks
    (answer (question companion) (value boss))
    (not (answer (question boss-ask-to-drinks)))
    =>
    (assert (ui-state
        (type question)
        (id boss-ask-to-drinks)
        (answers yes no))))

(defrule ask-boss-celebrating
    (answer (question companion) (value boss))
    (answer (question boss-ask-to-drinks) (value yes))
    (not (answer (question boss-celebrating)))
    =>
    (assert (ui-state
        (type question)
        (id boss-celebrating)
        (answers yes no))))

(defrule conclude-boss-bubbly
    (answer (question companion) (value boss))
    (answer (question boss-celebrating) (value yes))
    =>
    (assert (ui-state
        (type conclusion)
        (id bubbly))))

(defrule ask-boss-worried-trouble
    (answer (question companion) (value boss))
    (answer (question boss-celebrating) (value no))
    (not (answer (question boss-worried-trouble)))
    =>
    (assert (ui-state
        (type question)
        (id boss-worried-trouble)
        (answers yes no))))

(defrule ask-boss-talk-back
    (answer (question companion) (value boss))
    (answer (question boss-worried-trouble) (value yes))
    (not (answer (question boss-talk-back)))
    =>
    (assert (ui-state
        (type question)
        (id boss-talk-back)
        (answers yes no))))

(defrule conclude-boss-talk-back-wine
    (answer (question companion) (value boss))
    (answer (question boss-talk-back) (value no))
    =>
    (assert (ui-state
        (type conclusion)
        (id wine))))

(defrule ask-boss-asking-raise
    (answer (question companion) (value boss))
    (answer (question boss-ask-to-drinks) (value no))
    (not (answer (question boss-asking-raise)))
    =>
    (assert (ui-state
        (type question)
        (id boss-asking-raise)
        (answers yes no))))

(defrule ask-boss-just-promotion
    (answer (question companion) (value boss))
    (answer (question boss-asking-raise) (value no))
    (not (answer (question boss-just-promotion)))
    =>
    (assert (ui-state
        (type question)
        (id boss-just-promotion)
        (answers yes no))))

(defrule conclude-boss-stop-office
    (answer (question companion) (value boss))
    (or (answer (question boss-asking-raise) (value yes))
        (answer (question boss-just-promotion) (value yes)))
    =>
    (assert (ui-state
        (type stop)
        (id stop-do-in-office))))

(defrule ask-boss-seduce
    (answer (question companion) (value boss))
    (answer (question boss-just-promotion) (value no))
    (not (answer (question boss-seduce)))
    =>
    (assert (ui-state
        (type question)
        (id boss-seduce)
        (answers yes no))))

(defrule ask-boss-good-idea
    (answer (question companion) (value boss))
    (answer (question boss-seduce) (value yes))
    (not (answer (question boss-good-idea)))
    =>
    (assert (ui-state
        (type question)
        (id boss-good-idea)
        (answers yes no))))

(defrule conclude-boss-fancy-cocktail
    (answer (question companion) (value boss))
    (answer (question boss-good-idea) (value yes))
    =>
    (assert (ui-state
        (type conclusion)
        (id fancy-cocktail))))

(defrule conclude-boss-martini
    (answer (question companion) (value boss))
    (answer (question boss-good-idea) (value no))
    =>
    (assert (ui-state
        (type conclusion)
        (id martini))))

(defrule ask-boss-sleep-with-you
    (answer (question companion) (value boss))
    (or (answer (question boss-worried-trouble) (value no))
        (answer (question boss-seduce) (value no)))
    (not (answer (question boss-sleep-with-you)))
    =>
    (assert (ui-state
        (type question)
        (id boss-sleep-with-you)
        (answers yes no))))

(defrule conclude-boss-sleep-wine
    (answer (question companion) (value boss))
    (answer (question boss-sleep-with-you) (value no))
    =>
    (assert (ui-state
        (type conclusion)
        (id wine))))

(defrule conclude-boss-non-alcoholic
    (answer (question companion) (value boss))
    (or (answer (question boss-talk-back) (value yes))
        (answer (question boss-sleep-with-you) (value yes)))
    =>
    (assert (ui-state
        (type conclusion)
        (id non-alcoholic))))