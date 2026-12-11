(defrule ask-companion
    (not (answer (question companion)))
    =>
    (assert (ui-state
        (type question)
        (id companion)
        (answers boss group colleague client))))