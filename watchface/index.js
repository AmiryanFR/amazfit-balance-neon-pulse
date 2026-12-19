import { createWidget, widget, align, show_level, data_type } from '@zos/ui';

const HOUR_DIGITS = Array.from({ length: 10 }, (_, i) => `time_h_${i}.png`);
const MIN_DIGITS = Array.from({ length: 10 }, (_, i) => `time_m_${i}.png`);
const AOD_HOUR_DIGITS = Array.from({ length: 10 }, (_, i) => `aod_h_${i}.png`);
const AOD_MIN_DIGITS = Array.from({ length: 10 }, (_, i) => `aod_m_${i}.png`);
const NUM_WHITE = Array.from({ length: 10 }, (_, i) => `num_w_${i}.png`);
const NUM_CYAN = Array.from({ length: 10 }, (_, i) => `num_c_${i}.png`);
const NUM_AOD = Array.from({ length: 10 }, (_, i) => `num_aod_${i}.png`);
const WEEK_IMAGES = Array.from({ length: 7 }, (_, i) => `week_${i}.png`);
const WEATHER_IMAGES = Array.from({ length: 29 }, (_, i) => `weather_${i}.png`);

WatchFace({
  onInit() {},

  build() {
    this.buildNormal();
    this.buildAOD();
  },

  buildNormal() {
    const NORMAL = show_level.ONLY_NORMAL;

    // 1. Pure AMOLED Black Background + Subtle Tracks, Ticks & Neon Divider
    createWidget(widget.IMG, {
      x: 0,
      y: 0,
      w: 480,
      h: 480,
      src: 'bg.png',
      show_level: NORMAL
    });

    // 2. Left Perimeter Arc: Battery Progress (Neon Emerald #00E676)
    createWidget(widget.ARC_PROGRESS, {
      center_x: 240,
      center_y: 240,
      radius: 222,
      start_angle: -148,
      end_angle: -32,
      color: 0x00e676,
      line_width: 7,
      corner_flag: 1,
      type: data_type.BATTERY,
      show_level: NORMAL
    });

    // 3. Right Perimeter Arc: Steps Goal Progress (Neon Cyan #00F0FF)
    createWidget(widget.ARC_PROGRESS, {
      center_x: 240,
      center_y: 240,
      radius: 222,
      start_angle: 148,
      end_angle: 32,
      color: 0x00f0ff,
      line_width: 7,
      corner_flag: 1,
      type: data_type.STEP,
      show_level: NORMAL
    });

    // 4. Top Row: Weekday (MON..SUN) + Date (DD.MM)
    createWidget(widget.IMG_WEEK, {
      x: 162,
      y: 66,
      week_en: WEEK_IMAGES,
      week_tc: WEEK_IMAGES,
      week_sc: WEEK_IMAGES,
      show_level: NORMAL
    });

    createWidget(widget.IMG_DATE, {
      day_startX: 238,
      day_startY: 66,
      day_en_array: NUM_WHITE,
      day_sc_array: NUM_WHITE,
      day_tc_array: NUM_WHITE,
      day_zero: 1,
      day_follow: 0,
      day_space: 0,
      day_is_character: false,
      day_unit_en: 'sym_w_dot.png',
      day_unit_sc: 'sym_w_dot.png',
      day_unit_tc: 'sym_w_dot.png',
      month_startX: 276,
      month_startY: 66,
      month_en_array: NUM_WHITE,
      month_sc_array: NUM_WHITE,
      month_tc_array: NUM_WHITE,
      month_zero: 1,
      month_follow: 0,
      month_space: 0,
      month_is_character: false,
      show_level: NORMAL
    });

    // 5. Weather Row: Condition Icon + Current Temperature
    createWidget(widget.IMG_LEVEL, {
      x: 196,
      y: 102,
      image_array: WEATHER_IMAGES,
      image_length: WEATHER_IMAGES.length,
      type: data_type.WEATHER_CURRENT,
      show_level: NORMAL
    });

    createWidget(widget.TEXT_IMG, {
      x: 234,
      y: 106,
      w: 76,
      h: 24,
      font_array: NUM_WHITE,
      negative_image: 'sym_w_dash.png',
      unit_en: 'sym_w_deg.png',
      unit_sc: 'sym_w_deg.png',
      unit_tc: 'sym_w_deg.png',
      align_h: align.LEFT,
      h_space: 0,
      type: data_type.WEATHER_CURRENT,
      show_level: NORMAL
    });

    // 6. Hero Digital Time: HH (White) : (Neon Green) MM (Neon Cyan) + Seconds
    createWidget(widget.IMG_TIME, {
      hour_zero: 1,
      hour_startX: 100,
      hour_startY: 162,
      hour_array: HOUR_DIGITS,
      hour_space: 0,
      hour_align: align.LEFT,

      minute_zero: 1,
      minute_startX: 256,
      minute_startY: 162,
      minute_array: MIN_DIGITS,
      minute_space: 0,
      minute_align: align.LEFT,

      second_zero: 1,
      second_startX: 226,
      second_startY: 266,
      second_array: NUM_CYAN,
      second_space: 0,
      second_align: align.LEFT,

      show_level: NORMAL
    });

    // Neon Emerald Colon Separator
    createWidget(widget.IMG, {
      x: 228,
      y: 162,
      w: 24,
      h: 104,
      src: 'time_colon.png',
      show_level: NORMAL
    });

    // 7. Bottom Metrics Bar: Heart Rate (Left), Steps (Center), Battery (Right)
    // Heart Rate
    createWidget(widget.IMG, {
      x: 118,
      y: 322,
      w: 28,
      h: 28,
      src: 'icon_hr.png',
      show_level: NORMAL
    });

    createWidget(widget.TEXT_IMG, {
      x: 92,
      y: 356,
      w: 80,
      h: 24,
      font_array: NUM_WHITE,
      invalid_image: 'sym_w_dash.png',
      align_h: align.CENTER_H,
      h_space: 0,
      type: data_type.HEART,
      show_level: NORMAL
    });

    // Steps
    createWidget(widget.IMG, {
      x: 226,
      y: 322,
      w: 28,
      h: 28,
      src: 'icon_steps.png',
      show_level: NORMAL
    });

    createWidget(widget.TEXT_IMG, {
      x: 185,
      y: 356,
      w: 110,
      h: 24,
      font_array: NUM_WHITE,
      align_h: align.CENTER_H,
      h_space: 0,
      type: data_type.STEP,
      show_level: NORMAL
    });

    // Battery
    createWidget(widget.IMG, {
      x: 334,
      y: 322,
      w: 28,
      h: 28,
      src: 'icon_batt.png',
      show_level: NORMAL
    });

    createWidget(widget.TEXT_IMG, {
      x: 308,
      y: 356,
      w: 80,
      h: 24,
      font_array: NUM_WHITE,
      unit_en: 'sym_w_pct.png',
      unit_sc: 'sym_w_pct.png',
      unit_tc: 'sym_w_pct.png',
      align_h: align.CENTER_H,
      h_space: 0,
      type: data_type.BATTERY,
      show_level: NORMAL
    });
  },

  buildAOD() {
    const AOD = show_level.ONLY_AOD;

    // Minimal low-power (<10% OPR) Always-On Display: Outline HH:MM, Date, Battery
    createWidget(widget.IMG_TIME, {
      hour_zero: 1,
      hour_startX: 100,
      hour_startY: 162,
      hour_array: AOD_HOUR_DIGITS,
      hour_space: 0,
      hour_align: align.LEFT,

      minute_zero: 1,
      minute_startX: 256,
      minute_startY: 162,
      minute_array: AOD_MIN_DIGITS,
      minute_space: 0,
      minute_align: align.LEFT,

      show_level: AOD
    });

    createWidget(widget.IMG, {
      x: 228,
      y: 162,
      w: 24,
      h: 104,
      src: 'aod_colon.png',
      show_level: AOD
    });

    // Minimal AOD Date (DD.MM)
    createWidget(widget.IMG_DATE, {
      day_startX: 206,
      day_startY: 108,
      day_en_array: NUM_AOD,
      day_sc_array: NUM_AOD,
      day_tc_array: NUM_AOD,
      day_zero: 1,
      day_follow: 0,
      day_space: 0,
      day_is_character: false,
      day_unit_en: 'sym_aod_dot.png',
      day_unit_sc: 'sym_aod_dot.png',
      day_unit_tc: 'sym_aod_dot.png',
      month_startX: 239,
      month_startY: 108,
      month_en_array: NUM_AOD,
      month_sc_array: NUM_AOD,
      month_tc_array: NUM_AOD,
      month_zero: 1,
      month_follow: 0,
      month_space: 0,
      month_is_character: false,
      show_level: AOD
    });

    // Minimal AOD Battery %
    createWidget(widget.TEXT_IMG, {
      x: 190,
      y: 316,
      w: 100,
      h: 20,
      font_array: NUM_AOD,
      unit_en: 'sym_aod_pct.png',
      unit_sc: 'sym_aod_pct.png',
      unit_tc: 'sym_aod_pct.png',
      align_h: align.CENTER_H,
      h_space: 0,
      type: data_type.BATTERY,
      show_level: AOD
    });
  },

  onDestroy() {}
});
