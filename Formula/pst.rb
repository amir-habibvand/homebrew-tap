# typed: strict
# frozen_string_literal: true

class Pst < Formula
  desc "Keyboard-first clipboard manager"
  homepage "https://github.com/amir-habibvand/pst"
  url "https://github.com/amir-habibvand/pst/archive/refs/tags/v0.1.5.tar.gz"
  sha256 "f2c0c5ee6575620e3a2b6ef7fd595ff80a4509cc59f6644a5b658cc40037cc63"
  license "GPL-3.0-only"
  head "https://github.com/amir-habibvand/pst.git", branch: "main"

  bottle do
    root_url "https://github.com/amir-habibvand/pst/releases/download/v0.1.5"
    sha256 cellar: :any_skip_relocation, arm64_tahoe: "385c3c18e555553d5d83f65c8f6f69ed6532b62b6dacc889097093d2195816e2"
    sha256 cellar: :any_skip_relocation, arm64_sequoia: "07fc8921e3752baeb2e9c78a33fbfdea70e68e893e3beb7b114042f0b171adef"
  end

  depends_on "rust" => :build
  depends_on macos: :sonoma

  def install
    system "scripts/bundle.sh", prefix
    bin.install_symlink prefix/"Pst.app/Contents/MacOS/Pst" => "pst"
  end

  def caveats
    <<~EOS
      Start Pst with:
        pst start
      Then press Control-Shift-V to see what you copied.

      To teach Claude Code, Codex and other AI agents to use it:
        pst skill install
    EOS
  end

  test do
    ENV["PST_DIR"] = testpath/"data"
    system bin/"pst", "add", "hello"
    assert_match "hello", shell_output("#{bin}/pst search hello")
  end
end
