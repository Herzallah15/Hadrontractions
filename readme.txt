



**********************              class qrk                      **********************


                      *                                         *
                      *                Arguments                *

  qrk(ff, hdrn_t, mntm, flvr, qrk_hdrn_p)                                               .
 . ff ~ the numerical faction which is multiplied with the hadron in which the quark is .
 . mntm ~ is the momentum carried by the hadron, in which the quarks is                 .
 . flvr ~ is the flavour of the quark, e.g. u, d, uB, dB,...                            .
 . qrk_hdrn_p ~ is the position of the quark with flvr inside the hadron                .



                      *                                         *
                      *            The Methods                  *

 . gff()       gives the ff     value of a qrk-type object
 . ghdrn_t()   gives the hdrn_t value of a qrk-type object
 . gmntm()     gives the mntm   value of a qrk-tyoe object
 . gflvr()     gives the        flavor of a qrk-type object
 .gqrk_hdrn_p  gives the        position of a qrk-type object inside its hadron

*****************************************************************************************






**********************              class hdrn                     **********************


                      *                                         *
                      *                Arguments                *

  hdrn(ff, hdrn_t, mntm, *qrks)                                               .
 . ff ~ the numerical faction which is multiplied with the hadron                       .
 . hdrn_t ~ is the type of the hadron operator O, e.g. Nucleonp, Deltap, Pip...         .
 . In case you are interested in \bar O, then hdrn_t must end with B, e.g., for         .
 . \bar Nuelconp we write hdrn_t = NucleonpB                                            .
 . mntm ~ is the momentum carried by the hadron.                                        .
 . qrks ~ are the flavor constituents of the hadron operator O (NOT the ones of \bar O) .
 . e.g., if O is the operator for Nucleonp, then qrks = 'u', 'u', 'd'. For NucleonpB    .
 . we inter the same constituents, however with hdrn_t = NucleonpB                      .



                      *                                         *
                      *                Methods                  *

 . gff()       gives the ff     value of a hdrn-type object
 . ghdrn_t()   gives the hdrn_t value of a hdrn-type object
 . gmntm()     gives the mntm   value of a hdrn-tyoe object
 . O() gives a list of the quark constituents of the hadron




                      *      Overloaded                         *
                      *                 operators               *

  +:
     1.Case: add two hdrn-type objects to each others to form a super position state
        of two single hadrons, i.e., a state of the type mhdrn with Spr_Tns = 'S'
        and hn =2 (explained below)

     2.Case: add one hdrn-type object to an object of mhdrn-type containing arbitrary
        number of single-hadrons in superposition to form a mhdrn-type object
  *:
     1.Case: multiply one hdrn-type object with a numerical factor, i.e. multiply ff
       Of the hdrn-type object with this numerical factor.

     2.Case: multiply two hdrn-type objects with each others to form a tensor operator
       of two single hadrons, a state of the type mdrn with Spr_Tns = 'T'

     3.Case: multiply one hdrn-type operator with a tensor operator containing two 
       hdrn-type objects to form a tensor operator containing three operators, i.e.
       an operator of the type mhdrn with Spr_Tns = 'T' and hn = 3

*****************************************************************************************
























**********************              class prp                      **********************

prp Propagator(qT, q_P, H_T, H_ST ,H_P, qB_P, HB_T, HB_ST ,HB_P)                        .
The 1.  argument saves the type of the contracted quarks, i.e. u, d, s, c, t, b         .
The other arguments saves all further  informations about the contracted quarks,        .
as defined in the class qrk above, where B stands here for bar                          .         
                                                                                        .
Prpagator(...).info_bar() gives the quark bar in the propagator                         .
Prpagator(...).info gives() the (non-bar) quark in the propagator                       .





**********************              class two_quark                **********************

two_quark twoQ(q1, q2)                                                                  .
q1 and q2 represent objects of the class qrk                                            .
                                                                                        .
twoQ(q1, q2).qrkC() contracts the two quarks and gives                                  .
a propagator(i.e. object of the type prp) as an output or a zero                        .





**********************              class dgr                      **********************

dgr diagram(l, *prps)                                                                   .

The 1. argument "l" saves the expected length of the diagram                            .
The 2. argument is a list that contains propagators, which potentially can be a diagram .
                                                                                        .
The function check  checks whether this diagram is topologically possible or not        .


