import AVFoundation
import AppKit

let args = CommandLine.arguments
guard args.count >= 3 else { print("usage: frames <video> <outdir> [maxDim]"); exit(1) }
let url = URL(fileURLWithPath: args[1])
let outDir = URL(fileURLWithPath: args[2])
let maxDim: CGFloat = args.count > 3 ? CGFloat(Double(args[3]) ?? 0) : 0
try? FileManager.default.createDirectory(at: outDir, withIntermediateDirectories: true)
let asset = AVURLAsset(url: url)
guard let track = asset.tracks(withMediaType: .video).first else { print("no video track"); exit(2) }
let dur = CMTimeGetSeconds(asset.duration)
let fps = Double(track.nominalFrameRate)
let total = Int((dur * fps).rounded())
let size = track.naturalSize
print("duration \(dur) fps \(fps) frames \(total) size \(Int(size.width))x\(Int(size.height))")
let gen = AVAssetImageGenerator(asset: asset)
gen.requestedTimeToleranceBefore = .zero
gen.requestedTimeToleranceAfter = .zero
gen.appliesPreferredTrackTransform = true
if maxDim > 0 { gen.maximumSize = CGSize(width: maxDim, height: maxDim) }
var written = 0
for i in 0..<total {
    let t = CMTime(seconds: (Double(i) + 0.5) / fps, preferredTimescale: 60000)
    guard let cg = try? gen.copyCGImage(at: t, actualTime: nil) else { continue }
    let rep = NSBitmapImageRep(cgImage: cg)
    guard let data = rep.representation(using: .jpeg, properties: [.compressionFactor: 0.94]) else { continue }
    let name = String(format: "f_%04d.jpg", i)
    try? data.write(to: outDir.appendingPathComponent(name))
    written += 1
}
print("written \(written)")
