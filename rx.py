#!/usr/bin/env python2
# -*- coding: utf-8 -*-

##########################################
#   ----------Y A R D R A G E----------  #
#   Author: Gon Nespral (@gonespral)     #
#   MY OWN METHOD FOR BYPASSING ROLL     #
#   ING CODES. SAMY IS MY HERO           #
#   GNU Radio Python Flow Graph          #
#   Generated: Fri Oct 20 19:31:42 2017  #
##########################################

from gnuradio import analog
from gnuradio import blocks
from gnuradio import eng_notation
from gnuradio import filter
from gnuradio import gr
from gnuradio.eng_option import eng_option
from gnuradio.filter import firdes
from optparse import OptionParser
import math
import osmosdr
import time


class top_block(gr.top_block):

    def __init__(self):
        gr.top_block.__init__(self, "Top Block")

        ##################################################
        # Variables
        ##################################################
        self.squelch = squelch = -10
        self.samp_rate = samp_rate = 4e6
        self.samp_per_sym = samp_per_sym = 195
        self.chan_width = chan_width = 500e3
        self.chan_freq = chan_freq = 868.66e6
        self.centre_freq = centre_freq = 868e6

        ##################################################
        # Blocks
        ##################################################
        self.single_pole_iir_filter_xx_0 = filter.single_pole_iir_filter_ff(0.01, 1)
        self.osmosdr_RTLSDR = osmosdr.source( args="numchan=" + str(1) + " " + 'rtl_tcp=127.0.0.1:1234' )
        self.osmosdr_RTLSDR.set_sample_rate(samp_rate)
        self.osmosdr_RTLSDR.set_center_freq(centre_freq, 0)
        self.osmosdr_RTLSDR.set_freq_corr(0, 0)
        self.osmosdr_RTLSDR.set_dc_offset_mode(1, 0)
        self.osmosdr_RTLSDR.set_iq_balance_mode(0, 0)
        self.osmosdr_RTLSDR.set_gain_mode(True, 0)
        self.osmosdr_RTLSDR.set_gain(10, 0)
        self.osmosdr_RTLSDR.set_if_gain(20, 0)
        self.osmosdr_RTLSDR.set_bb_gain(20, 0)
        self.osmosdr_RTLSDR.set_antenna('', 0)
        self.osmosdr_RTLSDR.set_bandwidth(100, 0)

        self.low_pass_filter_0 = filter.fir_filter_ccf(10, firdes.low_pass(
        	20, samp_rate, 150e3, 5e3, firdes.WIN_HAMMING, 6.76))
        self.blocks_threshold_ff_0 = blocks.threshold_ff(3, 6, 0)
        self.blocks_tagged_file_sink_0 = blocks.tagged_file_sink(gr.sizeof_float*1, int(samp_rate))
        self.blocks_multiply_xx_0_0 = blocks.multiply_vcc(1)
        self.blocks_multiply_const_vxx_0 = blocks.multiply_const_vff((32.767, ))
        self.blocks_float_to_short_0 = blocks.float_to_short(1, 1)
        self.blocks_complex_to_mag_squared_0 = blocks.complex_to_mag_squared(1)
        self.blocks_burst_tagger_0 = blocks.burst_tagger(gr.sizeof_gr_complex)
        self.blocks_burst_tagger_0.set_true_tag('burst',True)
        self.blocks_burst_tagger_0.set_false_tag('burst',False)

        self.analog_sig_source_x_0 = analog.sig_source_c(samp_rate, analog.GR_SIN_WAVE, centre_freq - chan_freq, 1, 0)
        self.analog_quadrature_demod_cf_0 = analog.quadrature_demod_cf(1)

        ##################################################
        # Connections
        ##################################################
        self.connect((self.analog_quadrature_demod_cf_0, 0), (self.blocks_tagged_file_sink_0, 0))
        self.connect((self.analog_sig_source_x_0, 0), (self.blocks_multiply_xx_0_0, 1))
        self.connect((self.blocks_burst_tagger_0, 0), (self.analog_quadrature_demod_cf_0, 0))
        self.connect((self.blocks_complex_to_mag_squared_0, 0), (self.blocks_multiply_const_vxx_0, 0))
        self.connect((self.blocks_float_to_short_0, 0), (self.blocks_burst_tagger_0, 1))
        self.connect((self.blocks_multiply_const_vxx_0, 0), (self.single_pole_iir_filter_xx_0, 0))
        self.connect((self.blocks_multiply_xx_0_0, 0), (self.low_pass_filter_0, 0))
        self.connect((self.blocks_threshold_ff_0, 0), (self.blocks_float_to_short_0, 0))
        self.connect((self.low_pass_filter_0, 0), (self.blocks_burst_tagger_0, 0))
        self.connect((self.low_pass_filter_0, 0), (self.blocks_complex_to_mag_squared_0, 0))
        self.connect((self.osmosdr_RTLSDR, 0), (self.blocks_multiply_xx_0_0, 0))
        self.connect((self.single_pole_iir_filter_xx_0, 0), (self.blocks_threshold_ff_0, 0))

    def get_squelch(self):
        return self.squelch

    def set_squelch(self, squelch):
        self.squelch = squelch

    def get_samp_rate(self):
        return self.samp_rate

    def set_samp_rate(self, samp_rate):
        self.samp_rate = samp_rate
        self.osmosdr_RTLSDR.set_sample_rate(self.samp_rate)
        self.low_pass_filter_0.set_taps(firdes.low_pass(20, self.samp_rate, 150e3, 5e3, firdes.WIN_HAMMING, 6.76))
        self.analog_sig_source_x_0.set_sampling_freq(self.samp_rate)

    def get_samp_per_sym(self):
        return self.samp_per_sym

    def set_samp_per_sym(self, samp_per_sym):
        self.samp_per_sym = samp_per_sym

    def get_chan_width(self):
        return self.chan_width

    def set_chan_width(self, chan_width):
        self.chan_width = chan_width

    def get_chan_freq(self):
        return self.chan_freq

    def set_chan_freq(self, chan_freq):
        self.chan_freq = chan_freq
        self.analog_sig_source_x_0.set_frequency(self.centre_freq - self.chan_freq)

    def get_centre_freq(self):
        return self.centre_freq

    def set_centre_freq(self, centre_freq):
        self.centre_freq = centre_freq
        self.osmosdr_RTLSDR.set_center_freq(self.centre_freq, 0)
        self.analog_sig_source_x_0.set_frequency(self.centre_freq - self.chan_freq)


def main(top_block_cls=top_block, options=None):

    tb = top_block_cls()
    tb.start()
    try:
        print "[rx.py] Listening for data"
        raw_input("Press enter to stop")
    except EOFError:
        pass
    tb.stop()
    tb.wait()


if __name__ == '__main__':
    main()
