package com.temzit.nonogram

import android.content.Context

/** Own picture packs, one line each: category|name|size|bits. Bundled in assets, no network. */
class Picture(val category: String, val name: String, val size: Int, val cells: BooleanArray) { val id get() = "$category/$name/$size" }

object Pictures {
    fun parse(text: String): List<Picture> = text.lineSequence().filter { it.isNotBlank() }.map { l ->
        val f = l.split("|"); Picture(f[0], f[1], f[2].toInt(), f[3].map { it == '1' }.toBooleanArray())
    }.toList()
    fun load(c: Context): List<Picture> = parse(c.assets.open("packs.txt").bufferedReader(Charsets.UTF_8).use { it.readText() })
}
