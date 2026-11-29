// ghep_storyboard.swift - compose storyboard panels into PNG sheets (macOS, AppKit + Core Graphics).
// macOS port of ghep_storyboard.ps1 (System.Drawing needs Windows GDI+). Same parameters, same layout, same output names.
// Usage:
//   swift ghep_storyboard.swift -Manifest <manifest.json> -OutDir <dir> [-Cols 3] [-Rows 2] [-PanelWidth 640] [-SafeZone916]
// Parameter names are case-insensitive and take one or two dashes (-OutDir, --outdir).
// Manifest (UTF-8 JSON, BOM allowed):
//   { "title": "...", "panels": [ { "id": "S01", "frames": "f1-51 (2.13s)", "framing": "...", "action": "...", "dialogue": "...", "image": "flow/SB_S01.jpg" } ] }
// "image" may be absolute or relative to the manifest file. Vietnamese text is fine (Arial covers it).

import AppKit
import Foundation
import ImageIO

func fail(_ message: String) -> Never {
    FileHandle.standardError.write(("Error: " + message + "\n").data(using: .utf8)!)
    exit(1)
}

// PowerShell's [math]::Round and [int] casts round half to even; match them so sizes agree with the .ps1.
func roundEven(_ v: Double) -> Int { Int(v.rounded(.toNearestOrEven)) }

func str(_ v: Any?) -> String {
    switch v {
    case let s as String: return s
    case let n as NSNumber: return n.stringValue
    default: return ""
    }
}

func font(_ name: String, _ size: CGFloat, fallback: NSFont) -> NSFont {
    NSFont(name: name, size: size) ?? fallback
}

func color(_ r: Int, _ g: Int, _ b: Int, _ a: Int = 255) -> NSColor {
    NSColor(srgbRed: CGFloat(r) / 255, green: CGFloat(g) / 255, blue: CGFloat(b) / 255, alpha: CGFloat(a) / 255)
}

func main() {
    // ---- parameters ----
    var manifestArg: String?
    var outDirArg: String?
    var cols = 3, rows = 2, panelWidth = 640
    var safeZone916 = false

    let args = Array(CommandLine.arguments.dropFirst())
    var i = 0
    func value(_ name: String) -> String {
        guard i + 1 < args.count else { fail("\(name) needs a value.") }
        i += 1
        return args[i]
    }
    func positiveInt(_ name: String) -> Int {
        let raw = value(name)
        guard let v = Int(raw), v > 0 else { fail("\(name) needs a positive integer, got '\(raw)'.") }
        return v
    }
    while i < args.count {
        let raw = args[i]
        switch String(raw.drop(while: { $0 == "-" })).lowercased() {
        case "manifest": manifestArg = value(raw)
        case "outdir": outDirArg = value(raw)
        case "cols": cols = positiveInt(raw)
        case "rows": rows = positiveInt(raw)
        case "panelwidth": panelWidth = positiveInt(raw)
        case "safezone916": safeZone916 = true
        default: fail("Unknown parameter '\(raw)'.")
        }
        i += 1
    }
    guard let manifest = manifestArg else { fail("-Manifest is required.") }
    guard let outDir = outDirArg else { fail("-OutDir is required.") }

    // ---- manifest ----
    let fm = FileManager.default
    let manifestURL = URL(fileURLWithPath: manifest).standardizedFileURL
    guard fm.fileExists(atPath: manifestURL.path) else { fail("Manifest not found: \(manifest)") }
    let baseDir = manifestURL.deletingLastPathComponent()
    guard var bytes = try? Data(contentsOf: manifestURL) else { fail("Cannot read manifest: \(manifest)") }
    if bytes.starts(with: [0xEF, 0xBB, 0xBF]) { bytes = bytes.dropFirst(3) }
    let parsed: Any
    do { parsed = try JSONSerialization.jsonObject(with: bytes) } catch { fail("Manifest is not valid JSON: \(error.localizedDescription)") }
    guard let data = parsed as? [String: Any] else { fail("Manifest must be a JSON object.") }
    let panels: [[String: Any]]
    switch data["panels"] {
    case let list as [Any]: panels = list.compactMap { $0 as? [String: Any] }
    case let one as [String: Any]: panels = [one]
    default: panels = []
    }
    if panels.isEmpty { fail("Manifest has no panels.") }
    do { try fm.createDirectory(atPath: outDir, withIntermediateDirectories: true) } catch { fail("Cannot create OutDir: \(error.localizedDescription)") }

    // ---- layout (same numbers as the .ps1) ----
    let imgW = panelWidth
    let imgH = roundEven(Double(panelWidth) * 9 / 16)
    let capH = 150, pad = 24, headerH = 64
    let cellW = imgW, cellH = imgH + capH
    let pageW = pad + cols * (cellW + pad)
    let pageH = headerH + pad + rows * (cellH + pad)

    let fTitle = font("Arial-BoldMT", 22, fallback: .boldSystemFont(ofSize: 22))
    let fHead = font("Arial-BoldMT", 15, fallback: .boldSystemFont(ofSize: 15))
    let fBody = font("ArialMT", 13, fallback: .systemFont(ofSize: 13))
    let fLine = font("Arial-ItalicMT", 13, fallback: NSFontManager.shared.convert(.systemFont(ofSize: 13), toHaveTrait: .italicFontMask))
    let cBlack = color(20, 20, 20), cGrey = color(85, 85, 85), cLine = color(30, 70, 140)
    let cMiss = color(225, 225, 225), cFrame = color(40, 40, 40), cSafe = color(230, 40, 40, 220)

    let wrap = NSMutableParagraphStyle()
    wrap.lineBreakMode = .byWordWrapping

    let perPage = cols * rows
    let pages = (panels.count + perPage - 1) / perPage
    let sRGB = CGColorSpace(name: CGColorSpace.sRGB)!

    for p in 0..<pages {
        guard let ctx = CGContext(data: nil, width: pageW, height: pageH, bitsPerComponent: 8, bytesPerRow: 0,
                                  space: sRGB, bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue) else {
            fail("Cannot create a \(pageW)x\(pageH) bitmap.")
        }
        // Top-left origin, like System.Drawing.
        ctx.translateBy(x: 0, y: CGFloat(pageH))
        ctx.scaleBy(x: 1, y: -1)
        ctx.interpolationQuality = .high
        ctx.setShouldAntialias(true)
        NSGraphicsContext.current = NSGraphicsContext(cgContext: ctx, flipped: true)

        func text(_ s: String, _ f: NSFont, _ c: NSColor, _ r: CGRect) {
            ctx.saveGState()
            ctx.clip(to: r)
            NSAttributedString(string: s, attributes: [.font: f, .foregroundColor: c, .paragraphStyle: wrap])
                .draw(with: r, options: [.usesLineFragmentOrigin, .truncatesLastVisibleLine])
            ctx.restoreGState()
        }

        ctx.setFillColor(NSColor.white.cgColor)
        ctx.fill(CGRect(x: 0, y: 0, width: pageW, height: pageH))
        let titleText = "\(str(data["title"]))   |   \(p + 1)/\(pages)"
        text(titleText, fTitle, cBlack, CGRect(x: pad, y: 18, width: pageW - 2 * pad, height: 34))

        for slot in 0..<perPage {
            let idx = p * perPage + slot
            if idx >= panels.count { break }
            let pn = panels[idx]
            let c = slot % cols, r = slot / cols
            let x = pad + c * (cellW + pad)
            let y = headerH + pad + r * (cellH + pad)
            let dest = CGRect(x: x, y: y, width: imgW, height: imgH)

            let imageField = str(pn["image"])
            var imgPath = imageField
            if !imgPath.isEmpty && !imgPath.hasPrefix("/") {
                imgPath = baseDir.appendingPathComponent(imgPath.replacingOccurrences(of: "\\", with: "/")).path
            }
            if !imgPath.isEmpty && fm.fileExists(atPath: imgPath) {
                guard let src = CGImageSourceCreateWithURL(URL(fileURLWithPath: imgPath) as CFURL, nil),
                      let img = CGImageSourceCreateImageAtIndex(src, 0, nil) else {
                    fail("Cannot decode image: \(imgPath)")
                }
                // Cover-fit the source into the 16:9 box (center crop).
                let sr = Double(img.width) / Double(img.height)
                let dr = Double(imgW) / Double(imgH)
                var sx = 0, sy = 0, sw = img.width, sh = img.height
                if sr > dr { sw = roundEven(Double(sh) * dr); sx = roundEven(Double(img.width - sw) / 2) }
                else { sh = roundEven(Double(sw) / dr); sy = roundEven(Double(img.height - sh) / 2) }
                guard let crop = img.cropping(to: CGRect(x: sx, y: sy, width: sw, height: sh)) else {
                    fail("Cannot crop image: \(imgPath)")
                }
                ctx.saveGState()
                ctx.translateBy(x: dest.minX, y: dest.maxY)
                ctx.scaleBy(x: 1, y: -1)
                ctx.draw(crop, in: CGRect(x: 0, y: 0, width: dest.width, height: dest.height))
                ctx.restoreGState()
            } else {
                ctx.setFillColor(cMiss.cgColor)
                ctx.fill(dest)
                text("Missing image: " + imageField, fBody, cBlack, CGRect(x: x + 10, y: y + 10, width: imgW - 20, height: 60))
            }
            if safeZone916 {
                let sw916 = Double(imgH) * 9 / 16
                ctx.saveGState()
                ctx.setStrokeColor(cSafe.cgColor)
                ctx.setLineWidth(2)
                ctx.setLineDash(phase: 0, lengths: [6, 2])
                ctx.stroke(CGRect(x: Double(x) + (Double(imgW) - sw916) / 2, y: Double(y), width: sw916, height: Double(imgH)))
                ctx.restoreGState()
            }
            ctx.setStrokeColor(cFrame.cgColor)
            ctx.setLineWidth(2)
            ctx.stroke(dest)

            let head = "\(str(pn["id"]))    \(str(pn["frames"]))    \(str(pn["framing"]))"
            text(head, fHead, cBlack, CGRect(x: x, y: y + imgH + 6, width: imgW, height: 22))
            text(str(pn["action"]), fBody, cGrey, CGRect(x: x, y: y + imgH + 30, width: imgW, height: 64))
            let dialogue = str(pn["dialogue"])
            if !dialogue.isEmpty {
                text(dialogue, fLine, cLine, CGRect(x: x, y: y + imgH + 96, width: imgW, height: 52))
            }
        }

        NSGraphicsContext.current = nil
        let name = String(format: "storyboard_trang_%02d.png", p + 1)
        let outPath = (outDir as NSString).appendingPathComponent(name)
        guard let page = ctx.makeImage(),
              let dst = CGImageDestinationCreateWithURL(URL(fileURLWithPath: outPath) as CFURL, "public.png" as CFString, 1, nil) else {
            fail("Cannot write \(outPath)")
        }
        CGImageDestinationAddImage(dst, page, nil)
        if !CGImageDestinationFinalize(dst) { fail("Cannot write \(outPath)") }
        print("Wrote " + outPath)
    }
}

main()
