(deftemplate answer
    (slot question (type SYMBOL))
    (slot value (type SYMBOL)))

(deftemplate ui-state
    (slot type (type SYMBOL) (allowed-symbols question conclusion stop retry))
    (slot id (type SYMBOL))
    (multislot answers (type SYMBOL))
    (slot selection-mode (type SYMBOL) (allowed-symbols single multiple) (default single)))