# Home points for one match: win = 3, draw = 1, loss = 0.
# Set the two scores below to nonnegative numbers from 0 through 32767.
set $t0, 2          # home goals
set $t1, 2          # away goals
set $t2, 1          # one goal per team to cancel
compare:
    jz $t0, home_empty
    jz $t1, win
    sub $t0, $t2
    sub $t1, $t2
    jump compare
home_empty:
    jz $t1, draw
    set $t3, 0      # only away goals remain
    jump finish
win:
    set $t3, 3      # only home goals remain
    jump finish
draw:
    set $t3, 1      # both scores reached zero together
finish:
    show $t3
    whistle
