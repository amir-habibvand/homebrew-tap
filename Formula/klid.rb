# typed: strict
# frozen_string_literal: true

class Klid < Formula
  desc "Keyboard-first password manager"
  homepage "https://github.com/amir-habibvand/klid"
  url "https://github.com/amir-habibvand/klid/archive/refs/tags/v0.3.1.tar.gz"
  sha256 "2fada4338c89f642f5bfb7b2f502d533c1744aa3e60487dda0a3e9f39d9c6fdf"
  license "GPL-3.0-only"
  head "https://github.com/amir-habibvand/klid.git", branch: "main"

  bottle do
    root_url "https://github.com/amir-habibvand/klid/releases/download/v0.3.1"
    sha256 cellar: :any_skip_relocation, arm64_sequoia: "3da4ba30b385f915951dec0e2ff5fb977705a58b67ed735ba72cb200a975a0e8"
    sha256 cellar: :any_skip_relocation, arm64_tahoe: "b2e7edadb5536e3b2b60c4d7051fc09aa33c2b2db4b648ed9ad4ce7c088ff8f3"
  end

  depends_on "rust" => :build
  depends_on macos: :sonoma

  def install
    system "scripts/bundle.sh", prefix
    bin.install_symlink prefix/"Klid.app/Contents/MacOS/Klid" => "klid"
  end

  def caveats
    <<~EOS
      Create your vault, then start Klid:
        klid init
        klid start
      Then press Control-Shift-K to find a password.

      To teach Claude Code, Codex and other AI agents to use it:
        klid skill install
    EOS
  end

  test do
    ENV["KLID_DIR"] = testpath/"data"
    pipe_output("#{bin}/klid init", "correct horse battery\n", 0)
    pipe_output("#{bin}/klid add hello -g", "correct horse battery\n", 0)
    assert_match "hello", pipe_output("#{bin}/klid ls", "correct horse battery\n", 0)
  end
end
