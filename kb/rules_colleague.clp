(defrule ask-colleague-why
    (answer (question companion) (value colleague))
    (not (answer (question colleague-why)))
    =>
    (assert (ui-state
        (type question)
        (id colleague-why)
        (answers gripe-about-work ask-advice give-advice))))

(defrule ask-colleague-expensed
    (answer (question companion) (value colleague))
    (answer (question colleague-why) (value gripe-about-work))
    (not (answer (question colleague-expensed)))
    =>
    (assert (ui-state
        (type question)
        (id colleague-expensed)
        (answers yes no))))

(defrule ask-colleague-companion-male
    (answer (question companion) (value colleague))
    (answer (question colleague-expensed) (value yes))
    (not (answer (question colleague-companion-male)))
    =>
    (assert (ui-state
        (type question)
        (id colleague-companion-male)
        (answers yes no))))

(defrule ask-colleague-girls-night
    (answer (question companion) (value colleague))
    (answer (question colleague-companion-male) (value no))
    (not (answer (question colleague-girls-night)))
    =>
    (assert (ui-state
        (type question)
        (id colleague-girls-night)
        (answers yes no))))

(defrule ask-colleague-fired
    (answer (question companion) (value colleague))
    (answer (question colleague-why) (value ask-advice))
    (not (answer (question colleague-fired)))
    =>
    (assert (ui-state
        (type question)
        (id colleague-fired)
        (answers yes no))))

(defrule ask-colleague-scheming-promotion
    (answer (question companion) (value colleague))
    (answer (question colleague-fired) (value no))
    (not (answer (question colleague-scheming-promotion)))
    =>
    (assert (ui-state
        (type question)
        (id colleague-scheming-promotion)
        (answers yes no))))

(defrule ask-colleague-can-help
    (answer (question companion) (value colleague))
    (answer (question colleague-scheming-promotion) (value yes))
    (not (answer (question colleague-can-help)))
    =>
    (assert (ui-state
        (type question)
        (id colleague-can-help)
        (answers yes no))))

(defrule ask-colleague-bitchfest
    (answer (question companion) (value colleague))
    (or (answer (question colleague-scheming-promotion) (value no))
        (answer (question colleague-can-help) (value no)))
    (not (answer (question colleague-bitchfest)))
    =>
    (assert (ui-state
        (type question)
        (id colleague-bitchfest)
        (answers yes no))))

(defrule ask-colleague-invited-you
    (answer (question companion) (value colleague))
    (answer (question colleague-why) (value give-advice))
    (not (answer (question colleague-invited-you)))
    =>
    (assert (ui-state
        (type question)
        (id colleague-invited-you)
        (answers yes no))))

(defrule ask-colleague-handle-truth
    (answer (question companion) (value colleague))
    (answer (question colleague-invited-you) (value yes))
    (not (answer (question colleague-handle-truth)))
    =>
    (assert (ui-state
        (type question)
        (id colleague-handle-truth)
        (answers yes no))))

(defrule ask-colleague-performance-warning
    (answer (question companion) (value colleague))
    (answer (question colleague-invited-you) (value no))
    (not (answer (question colleague-performance-warning)))
    =>
    (assert (ui-state
        (type question)
        (id colleague-performance-warning)
        (answers yes no))))

(defrule ask-colleague-crier
    (answer (question companion) (value colleague))
    (or (answer (question colleague-handle-truth) (value no))
        (answer (question colleague-performance-warning) (value yes)))
    (not (answer (question colleague-crier)))
    =>
    (assert (ui-state
        (type question)
        (id colleague-crier)
        (answers yes no))))

(defrule conclude-colleague-beer
    (answer (question companion) (value colleague))
    (or (answer (question colleague-expensed) (value no))
        (answer (question colleague-girls-night) (value no))
        (answer (question colleague-bitchfest) (value yes)))
    =>
    (assert (ui-state
        (type conclusion)
        (id beer))))

(defrule conclude-colleague-lowball
    (answer (question companion) (value colleague))
    (or (answer (question colleague-companion-male) (value yes))
        (answer (question colleague-performance-warning) (value no)))
    =>
    (assert (ui-state
        (type conclusion)
        (id lowball))))

(defrule conclude-colleague-fancy-cocktail
    (answer (question companion) (value colleague))
    (or (answer (question colleague-girls-night) (value yes))
        (answer (question colleague-crier) (value no)))
    =>
    (assert (ui-state
        (type conclusion)
        (id fancy-cocktail))))

(defrule conclude-colleague-martini
    (answer (question companion) (value colleague))
    (or (answer (question colleague-fired) (value yes))
        (answer (question colleague-crier) (value yes)))
    =>
    (assert (ui-state
        (type conclusion)
        (id martini))))

(defrule conclude-colleague-wine
    (answer (question companion) (value colleague))
    (or (answer (question colleague-can-help) (value yes))
        (answer (question colleague-handle-truth) (value yes)))
    =>
    (assert (ui-state
        (type conclusion)
        (id wine))))

(defrule conclude-colleague-highball
    (answer (question companion) (value colleague))
    (answer (question colleague-bitchfest) (value no))
    =>
    (assert (ui-state
        (type conclusion)
        (id highball))))