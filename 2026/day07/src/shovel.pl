:- dynamic pts/2.

:- table coordinates/2.

:- use_module(library(clpq)).

% Parsing and storing as facts.

load:-
    load_file("../resources/input.txt").

load_file(File) :-
    retractall(pts(_, _)),
    parse_file(File, _).

parse_file(FileName, ParsedData) :-
    setup_call_cleanup(
        open(FileName, read, Stream),
        read_lines(Stream, ParsedData),
        close(Stream)
    ).

read_lines(Stream, []) :-
    at_end_of_stream(Stream),
    !.

read_lines(Stream, [ParsedLine|Rest]) :-
    read_line_to_string(Stream, Line),
    parse(Line, ParsedLine),
    read_lines(Stream, Rest).

parse(Line, Out):-
    re_matchsub("^(?<arg>[A-Z]+) +is +(?<rest>.+)$", Line, D, []),
    parse_rest(D.rest, ParsedRest),
    atom_string(Arg, D.arg),
    assertz(pts(Arg, ParsedRest)),
    Out = [Arg:ParsedRest].

parse_rest(In, Out):-
    re_matchsub("^(at +(?<x>[+-]?\\d+),(?<y>[+-]?\\d+))$", In, D, []),
    number_string(X, D.x),
    number_string(Y, D.y),
    Out = at(X, Y).

parse_rest(In, Out):-
    re_matchsub("^between +(?<p1>[A-Z]+) +and +(?<p2>[A-Z]+)$", In, D, []),
    atom_string(P1, D.p1),
    atom_string(P2, D.p2),
    Out = between(P1, P2).

parse_rest(In, Out):-
    re_matchsub("^(?<x>[+-]\\d+),(?<y>[+-]\\d+) +from +(?<p>[A-Z]+)$", In, D, []),
    atom_string(P, D.p),
    number_string(X, D.x),
    number_string(Y, D.y),
    Out = from([X, Y], P).

% One sided rule application approach for Part 1

coordinates(P, [X, Y]):-
    pts(P, at(X,Y)).
    
coordinates(P, [X, Y]):-
    pts(P, between(A, B)),
    coordinates(A, [Ax, Ay]),
    coordinates(B, [Bx, By]),
    X is (Ax + Bx)/2,
    Y is (Ay + By)/2.

/* coordinates(P, [X, Y]):-
    pts(M, between(P, B)),
    coordinates(M, [Mx, My]),
    coordinates(B, [Bx, By]),
    X is 2*Mx - Bx,
    Y is 2*My - By.

coordinates(P, [X, Y]):-
    pts(M, between(B, P)),
    coordinates(M, [Mx, My]),
    coordinates(B, [Bx, By]),
    X is 2*Mx - Bx,
    Y is 2*My - By. */

coordinates(P, [X, Y]):-
    pts(P, from([Dx, Dy], A)),
    coordinates(A, [Ax, Ay]),
    X is Dx + Ax,
    Y is Dy + Ay.

/* coordinates(P, [X, Y]):-
    pts(Q, from([Dx, Dy], P)),
    coordinates(Q, [Qx, Qy]),
    X is Qx - Dx,
    Y is Qy - Dy. */

% Equation Approach for Part 2

solve(Target, X, Y) :-
    findall(N-F, pts(N, F), Facts),
    names(Facts, Names0),     
    sort(Names0, Names),
    findall(N-v(_,_), member(N, Names), Vs),
    post(Facts, Vs),
    memberchk(Target-v(X0,Y0), Vs),
    inf(X0, X), sup(X0, X),
    inf(Y0, Y), sup(Y0, Y).

names([],[]).
names([X-between(Y,Z)|Rest], [X,Y,Z|OutRest]):-
    names(Rest,OutRest).
names([X-from(_,Z)|Rest], [X,Z|OutRest]):-
    names(Rest,OutRest).
names([X-at(_,_)|Rest], [X|OutRest]):-
    names(Rest,OutRest).

post([], _).
post([N-at(X, Y) | Rest], Vs) :-
    memberchk(N-v(Px, Py), Vs),
    { Px = X },
    { Py = Y },
    post(Rest, Vs).

post([N-from([X,Y], P) | Rest], Vs) :-
    memberchk(N-v(Nx, Ny), Vs),
    memberchk(P-v(Px, Py), Vs),
    { Nx = X + Px },
    { Ny = Y + Py },
    post(Rest, Vs).

post([N-between(P, Q) | Rest], Vs) :-
    memberchk(N-v(Nx, Ny), Vs),
    memberchk(P-v(Px, Py), Vs),
    memberchk(Q-v(Qx, Qy), Vs),
    { 2*Nx = Px + Qx },
    { 2*Ny = Py + Qy },
    post(Rest, Vs).
