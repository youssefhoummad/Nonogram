package com.temzit.nonogram

import android.content.Context

/** Own picture packs, one line each: category|name|size|bits|palette|colorDigits|level (1 easy to 4 expert)|full (1 = colours cover the whole grid, shown on the win screen)|logic (marks a picture added in 0.2.6, shown with a «جديد» badge). Bundled in assets, no network. */
class Picture(val category: String, val name: String, val size: Int, val cells: BooleanArray, val colors: IntArray, val level: Int = 1, val full: Boolean = false, val isNew: Boolean = false) { val id get() = "$category/$name/$size" }

object Pictures {
    fun parse(text: String): List<Picture> = text.lineSequence().filter { it.isNotBlank() }.map { l ->
        val f = l.split("|")
        val palette = f[4].split(",").map { 0xFF000000.toInt() or it.removePrefix("#").toInt(16) }
        val digits = f[5]
        Picture(f[0], f[1], f[2].toInt(), f[3].map { it == '1' }.toBooleanArray(), IntArray(digits.length) { palette[Character.digit(digits[it], 36)] }, f.getOrNull(6)?.toIntOrNull() ?: 1, f.getOrNull(7) == "1", f.getOrNull(8) == "logic")
    }.toList()
    /** Next picture at this size: prefer unsolved ones and avoid repeating the current one. */
    fun pick(all: List<Picture>, size: Int, done: (String) -> Boolean, avoid: String?): Picture {
        val at = all.filter { it.size == size }
        val fresh = at.filter { !done(it.id) && it.id != avoid }.ifEmpty { at.filter { it.id != avoid } }.ifEmpty { at }
        // 5x5 stays a gentle start; 10x10 and 15x15 start with the hardest unsolved boards.
        val pickLevel = if (size >= 10) fresh.maxOf { it.level } else fresh.minOf { it.level }
        return fresh.filter { it.level == pickLevel }.random()
    }
    /** New game at a chosen difficulty: pictures of this size whose level is in lo..hi, unsolved first, lowest level first. */
    fun pickRange(all: List<Picture>, size: Int, lo: Int, hi: Int, done: (String) -> Boolean, avoid: String?): Picture {
        val at = all.filter { it.size == size && it.level in lo..hi }.ifEmpty { all.filter { it.size == size } }
        val fresh = at.filter { !done(it.id) && it.id != avoid }.ifEmpty { at.filter { it.id != avoid } }.ifEmpty { at }
        return fresh.random()
    }
    fun load(c: Context): List<Picture> = parse(c.assets.open("packs.txt").bufferedReader(Charsets.UTF_8).use { it.readText() })
    /** The closest size that actually has pictures; an intent extra or an old preference can name a size with none. */
    fun nearestSize(all: List<Picture>, asked: Int): Int {
        val sizes = all.map { it.size }.distinct().sorted()
        return when {
            sizes.isEmpty() -> asked
            asked in sizes -> asked
            else -> sizes.minByOrNull { kotlin.math.abs(it - asked) } ?: asked
        }
    }
}
