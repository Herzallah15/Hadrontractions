**********************              class qrk                      **********************

a class to generate quarks that remember from  which  hadron  they   are.
ff corresponds to the the numerical factor, with which the hadron is multiplied
as we shall see later, to avoide double counting, only one quark takes the
numerical factor of the hadron, while all other quarks take the numerical facotr 1.
hdrn_t        =   the  hadron   type,   in   which   the   quark   lives
mntm          =   the      momentum      of      the      hadron
flvr          =   the        flavor        of     the      quark
qrk_hdrn_p    =   the    quark    position    inside    the    hadron
                      *                                         *
                      *            The Methods                  *
 . ghadron()   gives the hadorn, in which the quark exists
 . gff()       gives the numerical factor multiplied with the quark
 . ghdrn_t()   gives the hadron type, in which the quark exists
 . gmntm()     gives the momentum carried by the hadron
 . gflvr()     gives the falvor of the quark
 .gqrk_hdrn_p  gives the position of the quark inside the hadron

*****************************************************************************************



**********************              class hdrn                     **********************


A class to generate one single-hadron state, that  has no  superposition.
This will be the most important calss, from which all other classes with
multihadrons      and      superpositions      will     be     generated.
All     properties       of      the hadron are inherited by the  quarks.
hdrn_t corresponds to the type of the hadron. It must end with B in case
the     hadron     is         taken     to         be     in         bar.
ff corresponds to the numerical factor multiplied by the qurak structure
mntm    is     the      momentum       carried       by    the    hadron
qrks corresponds to the flavor structure of the  hadron,  they  must  be
given  in   the   correct   order,   e.g.,    for   Nucleonp   we   have
flavor structure is uud, and hence, qrks must be given as: 'u', 'u', 'd'
barness   will     be     used   as  True in   the  bar  fuction,  which
creates          the          corresponding    bar-version of the hadron.
This means, when the suer wants to define a new state of   hadrons,  the
argument barness should not be given by the user. It is only for     the
function bar, which, takes care of obtaining the bar   of   the    state.
O is a function to generate a list of all quarks (qrk-type) inside of it.
O is the most important attribute, since the communication between   the
hadrons and/or multihadron states happens through the total        quark
structure of the final state. Further more O can take an        argument
"ffex" if we need the quark structure multiplied    by an  extra  factor,
as required for multi-hadron states like h2 and h3s. When  the hdrn-type
object is called via bar, the block under "if barness" is      evaluated
otherwise, the block under "if not barness" will be executed accordingly
the numerical factor of the hadron is forwarded to only one        quark
all     other     quarks     obtain    a    numerical  factor    of    1

The following operators are overloaded:

****** __eq__ ****** as follows:
1. The attribute gallprp gives all properties of the hadron, namely:
[hadrontype, momentum, flvr structure, barness]
2. It checks wheather other is of the type hdrn, then it checks if
the lists obtained from gallprp are equal. If yes it gives true,
otherwise it gives false.


****** __add__ ****** ****** __sub__ ****** as follows:

I: If other is a hdrn-typed object:
1. It checks first if the two hadrons are equal, if yes, it adds their
numerical factors to each others and gives a hadron with the same
flavor structure but with different numerical factor.
2. If both hadrons are not equal, it gives a mhdrn-typed object made
of these two hadrons, i.e. a superposition of these two hadrons.

II: If other is a superposition of hdrn objects:
1. It checks if self is equal to one of the hadrons in other, if yes
it adds both to each others and gives back a new superposition with
the same length, otherwise it adds self to the superposition and
increase the length by 1.

III: If we have a minus, then it is considered as plus as follows:
self  - other = self  + ( -1 * other )
other - self  = other + ( -1 * self  )


****** __mul__ ****** ****** __rmul__ ****** as follows:

I: If other is a int or float number:
1. we multiply the numerical factor of hdrn with other and generate
the same quark with the new numerical factor. The same thing is
done for the __truediv__ and __rtruediv__ operators

II: If other is a hdrn-typed object:
1. Generate a h2-typed object, i.e. a two-hadron state, where the
first hadron is "self" and the other one is "other"

III: If other is an mhdrn-typed object:
1. Generate a mh2-typed object, i.e. a superposition state, where
each term is a h2-typed object.

IV: If other is an h2 object:
1. Generate a h3-typed object, i.e. a state of three hadrons
multiplied with each others.

V: If other is an mh2-typed object:
1. Generate a mh3-typed object, i.e. a superposition state, where
each term is a h3-typed object.

VI: If other is a h3-typed object:
1. return a h4-typed object.


VII: If other is an mh3-typed object:
1. Generate a mh4-typed object, i.e. a superposition state, where
each term is a h4-typed object.

VIII: For __rmul__ we do exactly the same as for __mul__ but
with different ordering for the cases 2-7

*****************************************************************************************



**********************             function barOH                   **********************


function     to     generate    the   bar version of a one single-hadron.
if the hadron is to be taken in bar, then its name will    be    changed
B is removed  when  taking  the  bar of a hadron which is already in bar
or  B is   added    in  when     the    hadron    is    not    in    bar.
The idea is: It takes all properties of the hadron as they are       and 
create a new hadron, with the same properties, except:  barness-argument
is forwarded as true, and the quarks are forwarded in reversed     order.

**********************               function bar                   **********************

It takes any state of hadrons, and takes each term separately and  gives
back the same object, but with hadrons are in reversed order and    each
hadron is taken in barOH. This is the general function that is used   to
obtain any state of the type hdrn, mhdrn, h1, h2, h3, h4, mh2, mh2,  mh3
or        mh4        in          bar.

*****************************************************************************************



**********************              class mhdrn                     **********************

this  calss  is  a  superposition     of     single-hadron     operators
sts_n = number of states. It tells how many hadorns are in superposition
hdrns              are                    hdrn-type              objects
get-functions to extract all   relevant     infromations  from the mhdrn
glngt: function    to   get    the    length    of   the   superposition
gOhdrn: function  to  pick up    one hadron   with        number "nhdrn"
gAhdrn: function   to   give  all hadrons in the superposition in a list

The following operators are overloaded:

****** __add__ ****** ****** __sub__ ****** as follows:
I: If other is of type mhdrn:
1. add        two       mhdrn       states       to       each       others
II: If other is of type hdrn
1. See if other    can be added to one of the hadrons of the superposition
2. Otherwise add it to the superposition as a new term and hence  increase
the length   of          the          superposition          by          1.
III: If we have a minus, then it is considered as plus as follows:
self  - other = self  + ( -1 * other )
other - self  = other + ( -1 * self  )


****** __mul__ ****** ****** __rmul__ ****** as follows:
