:- use_module(library(pcre)).

:- dynamic cmd/1.

read_single_line(Parts) :-
    open("../resources/input.txt", read, Stream),
    read_line_to_string(Stream, Line),
    close(Stream),
    parse_line(Line, Parts),
    retractall(cmd(_)),
    assert_all(Parts).

assert_all([]).

assert_all([X|Xs]):-
    assertz(cmd(X)),
    assert_all(Xs).


parse_line(Line, Parts) :-
    split_string(Line, " ", "[]", Parts).


apply(Cmd, In, Out):-
    re_match("^oct$", Cmd),
    oct(In, Out);
    re_match("^bksp$", Cmd),
    bksp(In, Out);
    re_matchsub("^(?<arg1>\\d)->(?<arg2>\\d)$", Cmd, D, []),
    re_replace(D.arg1/g, D.arg2, In, Out);
    re_matchsub("^(?<op>\\*|/)(?<arg>\\d)$", Cmd, D, []),
    number_string(InI, In),
    number_string(Arg, D.arg),
    artihmatic_cmd(InI, D.op, Arg, OutI),
    number_string(OutI, Out);
    re_match("^\\d$", Cmd),
    add(In, Cmd, Out).

artihmatic_cmd(In, Op, Arg, Out) :-
    (   Op == "/" -> Out is In // Arg
    ;   Op == "*" -> Out is In * Arg
    ).

oct(Dec, Oct):-
    number_string(DecI, Dec),
    format(string(Oct), "~8r", [DecI]).

bksp(In, Out):-
    sub_string(In, 0, _, 1, Rest),
    (   Rest == "" -> Out = "0" ; Out = Rest ).

add("0", B, B):-!.
add(A, B, AB):-
    string_concat(A, B, AB).


apply_times(0, Arg, Arg).

apply_times(N, Arg, Res2) :-
    N > 0,
    cmd(Cmd),
    apply(Cmd, Arg, Res1),
    N1 is N - 1,
    apply_times(N1, Res1, Res2).



part1(Sum):-
    findall(R, (between(0, 3, N), apply_times(N, "0", R)), Alle),
    sort(Alle, Eindeutig),
    maplist(number_string, Nums, Eindeutig),
    sum_list(Nums, Sum).

explore([], Seen, Seen).
explore([S|Queue], Seen0, Seen) :-
    findall(N,
            ( cmd(C), apply(C, S, N), valid(N), \+ memberchk(N, Seen0) ),
            New0),
    sort(New0, New),
    append(Seen0, New, Seen1),
    append(Queue, New, Queue1),
    explore(Queue1, Seen1, Seen).

reach(Start, Seen) :-
    explore([Start], [Start], Seen).

valid(S) :-
    catch(number_string(N, S), _, fail),
    N >= 0,
    N =< 9999.

part2(Sum):-
    reach("0", Seen),
    sort(Seen, Eindeutig),
    maplist(number_string, Nums, Eindeutig),
    sum_list(Nums, Sum).

% run w/ read_single_line(_), part1/2(S).